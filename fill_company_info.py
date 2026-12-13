"""把公司真实联系信息填入全站：页脚 / 结构化数据 / 联系页 / 关于页。
幂等：可重复运行，不会重复添加。"""
from pathlib import Path
import re, json

SITE = Path("yepzparts-site")

COMPANY = "Guangzhou Yangzeng Auto Parts Co., Ltd"
ADDRESS = "Economic & Technology Development Zone, Taiping Town, Conghua Area, Guangzhou City, Guangdong Province, China"
EMAIL = "auto@yzautoparts.com"
TEL = "+86-20-37512119"
WHATSAPP = "+86-13926188016"
WECHAT = "+86-13926188016"
WA_LINK = "https://wa.me/8613926188016"
TEL_LINK = "tel:+862037512119"

# ---------- 1. 全站页脚 Contact 块 + 版权行 ----------
FOOTER_CONTACT = (
    '<div><h3>Contact</h3><ul>'
    f'<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li>'
    f'<li>Tel: <a href="{TEL_LINK}">{TEL}</a></li>'
    f'<li>WhatsApp / WeChat: <a href="{WA_LINK}" target="_blank" rel="noopener">{WHATSAPP}</a></li>'
    '<li><a href="contact.html">RFQ form</a></li>'
    f'<li>{ADDRESS}</li>'
    '</ul></div>'
)

# ---------- 2. Organization 结构化数据字段 ----------
def enrich_org(obj):
    if not isinstance(obj, dict):
        return obj
    t = obj.get("@type")
    targets = []
    if t == "Organization":
        targets.append(obj)
    elif isinstance(t, list) and "Organization" in t:
        targets.append(obj)
    if isinstance(obj.get("@graph"), list):
        for x in obj["@graph"]:
            if isinstance(x, dict) and (x.get("@type") == "Organization" or
               (isinstance(x.get("@type"), list) and "Organization" in x["@type"])):
                targets.append(x)
    for o in targets:
        o["legalName"] = COMPANY
        o["name"] = "YepzTiming"
        o["email"] = EMAIL
        o["telephone"] = TEL
        o["address"] = {
            "@type": "PostalAddress",
            "streetAddress": "Economic & Technology Development Zone, Taiping Town, Conghua Area",
            "addressLocality": "Guangzhou City",
            "addressRegion": "Guangdong Province",
            "addressCountry": "CN",
        }
        o["contactPoint"] = [{
            "@type": "ContactPoint",
            "contactType": "sales",
            "email": EMAIL,
            "telephone": TEL,
            "availableLanguage": ["English", "Spanish", "Portuguese"],
        }]
    return obj


changed = {"footer": 0, "schema": 0, "email": 0, "copyright": 0, "contact": 0, "about": 0}

for f in sorted(SITE.glob("*.html")):
    t = f.read_text(encoding="utf-8")
    orig = t

    # 全局邮箱替换（mailto、正文、schema 文本都覆盖）
    t = t.replace("sales@yepztiming.com", EMAIL)

    # 页脚 Contact 块（3 种旧变体统一替换）
    t, n = re.subn(r'<div><h3>Contact</h3><ul>.*?</ul></div>', FOOTER_CONTACT, t, flags=re.S, count=1)
    if n:
        changed["footer"] += 1

    # 版权行用法定公司名
    t, n = re.subn(r'&copy; 2026 YepzTiming\. All rights reserved\.',
                   f'&copy; 2026 {COMPANY}. All rights reserved.', t, count=1)
    if n:
        changed["copyright"] += 1

    # Organization 结构化数据：解析→注入→写回（仅含 Organization 的块）
    def repl_script(m):
        sc = m.group(1)
        if '"Organization"' not in sc:
            return m.group(0)
        try:
            obj = json.loads(sc)
            enrich_org(obj)
            return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=2) + '</script>'
        except Exception:
            return m.group(0)

    t2 = re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl_script, t, flags=re.S)
    if t2 != t:
        changed["schema"] += 1
        t = t2

    # 联系页：替换侧栏 aside 内容
    if f.name == "contact.html":
        # WhatsApp 按钮链接与文案
        t = t.replace('href="https://wa.me/YOUR_WHATSAPP_NUMBER"', f'href="{WA_LINK}"')
        new_aside = (
            '<aside class="contact-info">\n'
            '    <h3>Prefer to talk now?</h3>\n'
            f'    <p>Reach our sales team directly. We reply to part-number enquiries quickly — send the OE number and a photo of the old part.</p>\n'
            f'    <a class="whatsapp" href="{WA_LINK}" target="_blank" rel="noopener">Chat on WhatsApp · {WHATSAPP}</a>\n'
            '    <h3 style="margin-top:26px">Get in touch</h3>\n'
            f'    <p><strong>Company:</strong> {COMPANY}</p>\n'
            f'    <p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>\n'
            f'    <p><strong>Telephone:</strong> <a href="{TEL_LINK}">{TEL}</a></p>\n'
            f'    <p><strong>WhatsApp / WeChat:</strong> {WHATSAPP}</p>\n'
            f'    <p><strong>Address:</strong> {ADDRESS}</p>\n'
            '    <h3 style="margin-top:26px">What to include</h3>\n'
            '    <p>OE number, vehicle details, quantity, destination country and packaging requirement. This lets us quote accurately in one reply.</p>\n'
            '  </aside>'
        )
        t, n = re.subn(r'<aside class="contact-info">.*?</aside>', new_aside, t, flags=re.S, count=1)
        if n:
            changed["contact"] += 1
        # 表单已改为 mailto 开箱即用方案（见 contact.html 内联脚本），
        # 这里仅确保提示文字里的邮箱是真实地址，不再注入 YOUR_FORM_ID 旧提示。
        t = t.replace(
            f'<a href="mailto:auto@yzautoparts.com">auto@yzautoparts.com</a>.',
            f'<a href="mailto:{EMAIL}">{EMAIL}</a>.'
        )

    # 关于页：首段加入法定公司名与地址
    if f.name == "about.html":
        old = "YepzTiming is a manufacturing business specialising in automotive timing kits, belt tensioners, timing pulleys and idler pulleys."
        new = (f"{COMPANY} (brand: YepzTiming) is a manufacturing business specialising in automotive timing kits, belt tensioners, timing pulleys and idler pulleys. "
               f"Our factory is located at {ADDRESS}. "
               "YepzTiming is the dedicated timing-system brand of the company; our sister brand YepzParts serves the wider auto-parts market through a separate store.")
        if old in t:
            t = t.replace(old, new)
            changed["about"] += 1

    if t != orig:
        f.write_text(t, encoding="utf-8")

print("Filled company info:", changed)
print("Total pages:", len(list(SITE.glob("*.html"))))
