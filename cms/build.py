# -*- coding: utf-8 -*-
"""CMS 构建引擎：读取 content/products/*.json，生成静态产品页面。
部署平台在后台内容变化后自动运行本脚本，网站随之更新。
"""
import json
import html
import re
import shutil
from pathlib import Path
from datetime import date

ROOT = Path(__file__).resolve().parent          # cms/
SITE = ROOT.parent / "yepzparts-site"           # 输出目录
CONTENT = ROOT / "content" / "products"
DOMAIN = "https://www.yepztiming.com"
TODAY = date.today().isoformat()

# ---------- company settings (editable in CMS) ----------
_settings_file = ROOT / "content" / "settings" / "company.json"
_settings = json.loads(_settings_file.read_text(encoding="utf-8")) if _settings_file.exists() else {}
COMPANY = _settings.get("company_name", "Guangzhou Yangzeng Auto Parts Co., Ltd")
EMAIL = _settings.get("email", "auto@yzautoparts.com")
TEL = _settings.get("telephone", "+86-20-37512119")
WHATSAPP = _settings.get("whatsapp", "+86-13926188016")
WECHAT = _settings.get("wechat", "+86-13926188016")
ADDRESS = _settings.get("address", "Economic & Technology Development Zone, Taiping Town, Conghua Area, Guangzhou City, Guangdong Province, China")
WA_LINK = "https://wa.me/" + re.sub(r"[^0-9]", "", WHATSAPP)
TEL_LINK = "tel:" + re.sub(r"[^0-9+]", "", TEL)


def e(s):
    return html.escape(str(s or ""), quote=True)


# ---------- load products ----------
products = []
for f in sorted(CONTENT.glob("*.json")):
    try:
        products.append(json.loads(f.read_text(encoding="utf-8")))
    except Exception as ex:
        print("skip bad file", f.name, ex)

CATS = {
    "timing-chain-kits": ("Timing chain kits", "timing-chain-kits.html"),
    "timing-belt-kits": ("Timing belt kits", "timing-belt-kits.html"),
    "tensioners": ("Belt tensioners", "tensioners.html"),
    "idlers": ("Idler pulleys", "idlers.html"),
    "pulleys": ("Timing pulleys & sprockets", "pulleys.html"),
}
for p in products:
    p.setdefault("category", "tensioners")
    p.setdefault("brand", "Aftermarket")
    p.setdefault("oe_numbers", [])
    p.setdefault("fitment", [])
    p.setdefault("components", [])

# ---------- shared schema ----------
ORG = {"@context": "https://schema.org", "@type": "Organization", "@id": DOMAIN + "/#organization",
       "name": "YepzTiming", "legalName": COMPANY, "url": DOMAIN,
       "logo": DOMAIN + "/assets/yepztiming-logo.png", "email": EMAIL, "telephone": TEL,
       "address": {"@type": "PostalAddress", "streetAddress": "Economic & Technology Development Zone, Taiping Town, Conghua Area",
                   "addressLocality": "Guangzhou City", "addressRegion": "Guangdong Province", "addressCountry": "CN"},
       "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "email": EMAIL,
                         "telephone": TEL, "availableLanguage": ["English", "Spanish", "Portuguese"]}]}
WEBSITE = {"@context": "https://schema.org", "@type": "WebSite", "@id": DOMAIN + "/#website",
           "url": DOMAIN, "name": "YepzTiming", "publisher": {"@id": DOMAIN + "/#organization"}, "inLanguage": "en"}

# ---------- header / footer (match the live site's unified nav) ----------
NAV_ITEMS = [("index.html", "Home", "home"), ("about.html", "About Us", "about"),
             ("products.html", "Products", "products"), ("fitment.html", "OE / Fitment", "fitment"),
             ("faq.html", "FAQ", "faq"), ("contact.html", "Contact Us", "contact")]
SUBMENU = [("timing-chain-kits.html", "Timing Chain Kits"), ("timing-belt-kits.html", "Timing Belt Kits"),
           ("tensioners.html", "Belt Tensioners"), ("idlers.html", "Idler Pulleys"),
           ("pulleys.html", "Timing Pulleys"), ("products.html", "All Products")]


def header(active=""):
    links = []
    for href, label, key in NAV_ITEMS:
        cls = ' class="active"' if key == active else ""
        if key == "products":
            dd = "\n          ".join(f'<a href="{h}">{l}</a>' for h, l in SUBMENU)
            pc = "nav-parent active" if active == "products" else "nav-parent"
            links.append(f'<div class="nav-group"><a href="{href}" class="{pc}">{label} <span class="caret">&#9662;</span></a><div class="nav-dropdown">{dd}</div></div>')
        else:
            links.append(f'<a href="{href}"{cls}>{label}</a>')
    nav = "\n      ".join(links)
    return f'''<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="YepzTiming home"><img src="assets/yepztiming-logo.png" alt="YepzTiming logo" width="96" height="69"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="primary-nav"><span class="hamburger">&#9776;</span> Menu</button>
    <nav class="nav" id="primary-nav" aria-label="Primary navigation">
      {nav}
      <span class="lang-switch" aria-label="Language">
        <button type="button" class="lang-btn is-active" data-lang="en" aria-pressed="true">EN</button><span class="lang-sep">/</span>
        <button type="button" class="lang-btn" data-lang="es" aria-pressed="false">ES</button><span class="lang-sep">/</span>
        <button type="button" class="lang-btn" data-lang="pt" aria-pressed="false">PT</button>
      </span>
    </nav>
  </div>
</header>'''


FOOTER = f'''<footer class="site-footer"><div class="container"><div class="footer-grid">
<div><img src="assets/yepztiming-logo.png" alt="YepzTiming" width="118"><p>Factory-direct timing chain kits, timing belt kits, tensioners, pulleys and idlers for distributors, importers and repair shops worldwide.</p></div>
<div><h3>Products</h3><ul><li><a href="timing-chain-kits.html">Timing chain kits</a></li><li><a href="timing-belt-kits.html">Timing belt kits</a></li><li><a href="products.html">All products</a></li><li><a href="fitment.html">OE cross reference</a></li></ul></div>
<div><h3>Company</h3><ul><li><a href="about.html">About us</a></li><li><a href="faq.html">MOQ, samples &amp; lead time</a></li><li><a href="contact.html">Request a quote</a></li></ul></div>
<div><h3>Contact</h3><ul><li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Tel: <a href="{TEL_LINK}">{TEL}</a></li><li>WhatsApp / WeChat: <a href="{WA_LINK}" target="_blank" rel="noopener">{WHATSAPP}</a></li><li><a href="contact.html">RFQ form</a></li><li>{ADDRESS}</li></ul></div>
</div><div class="footer-bottom"><span>&copy; 2026 {COMPANY}. All rights reserved.</span><span>Aftermarket replacement parts. Vehicle and OEM names are used for fitment reference only.</span></div></div></footer>'''


def wrap(filename, title, desc, body, *, active="", schemas=None, crumbs=None, canonical=None):
    allsch = [ORG, WEBSITE] + (schemas or [])
    ld = "\n".join('<script type="application/ld+json">' + json.dumps(s, ensure_ascii=False, indent=2) + "</script>" for s in allsch)
    bc = ""
    if crumbs:
        items = "".join(f'<a href="{e(h)}">{e(t)}</a><span> / </span>' for h, t in crumbs[:-1])
        items += f'<span>{e(crumbs[-1][1])}</span>'
        bc = f'<div class="container"><nav class="breadcrumbs" aria-label="Breadcrumb">{items}</nav></div>'
    can = canonical or f"{DOMAIN}/{filename}"
    doc = f'''<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(can)}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(can)}">
<link rel="icon" href="assets/yepztiming-logo.png" type="image/png"><link rel="stylesheet" href="assets/style.css">
{ld}</head><body><a class="skip" href="#main">Skip to content</a>{header(active)}<main id="main">{bc}{body}</main>{FOOTER}
<script src="assets/script.js"></script><script src="assets/i18n.js" defer></script></body></html>'''
    (SITE / filename).write_text(doc, encoding="utf-8")


def card(p):
    oe = p["oe_numbers"][0] if p.get("oe_numbers") else "Aftermarket replacement"
    img = p.get("image") or ""
    media = f'<img src="{e(img)}" alt="{e(p["sku"])}" loading="lazy">' if img else '<div class="product-visual"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="30" fill="none" stroke="#0c6fb3" stroke-width="8"/></svg></div>'
    return f'''<article class="product-card"><div class="media">{media}</div>
<div class="body"><span class="badge">{e(p['brand'])}</span>
<h3><a href="product-{e(p['sku'].lower())}.html">{e(p['sku'])} {e(p['name'].split(' ',2)[-1] if ' ' in p['name'] else 'Component')}</a></h3>
<p>OE reference: <code>{e(oe)}</code> &middot; {e(str(p.get('application',''))[:35])}</p>
<a class="learn" href="product-{e(p['sku'].lower())}.html">View details &rarr;</a></div></article>'''


def detail_filename(p):
    return f"product-{p['sku'].lower()}.html"


# ---------- detail pages ----------
for p in products:
    fn = detail_filename(p)
    oes = p.get("oe_numbers", [])
    oe_html = " &nbsp; ".join(f"<code>{e(o)}</code>" for o in oes) if oes else "<span>To be confirmed</span>"
    rows = "".join(
        f"<tr><td>{e(f.get('make',''))}</td><td>{e(f.get('model',''))}</td><td>{e(f.get('engine',''))}</td><td>{e(f.get('year',''))}</td></tr>"
        for f in p.get("fitment", []))
    comps = p.get("components", [])
    comp_html = " &nbsp; ".join(f"<code>{e(c)}</code>" for c in comps) if comps else ""
    img = p.get("image") or ""
    gallery = f'<img src="{e(img)}" alt="{e(p["sku"])}" loading="lazy">' if img else '<div class="product-visual"><svg viewBox="0 0 120 120"><circle cx="60" cy="60" r="30" fill="none" stroke="#0c6fb3" stroke-width="8"/></svg></div>'
    cinfo = CATS.get(p["category"], ("Components", "products.html"))
    # 交叉参考号与规格（公开技术数据，纯文本利于 Google 索引）
    xrefs = p.get("cross_refs", []) or []
    xref_html = " &nbsp; ".join(f"<code>{e(x)}</code>" for x in xrefs) if xrefs else ""
    specs = p.get("specs", {}) or {}
    spec_html = " &nbsp;|&nbsp; ".join(f"{e(k.replace('_',' ').title())}: {e(v)}" for k, v in specs.items() if v) if specs else ""
    pschema = {"@context": "https://schema.org", "@type": "Product", "name": p["name"],
               "sku": p["sku"], "brand": {"@type": "Brand", "name": p["brand"]},
               "description": p.get("description", ""),
               "image": DOMAIN + "/" + img if img else DOMAIN + "/assets/yepztiming-logo.png",
               "category": cinfo[0]}
    title = f"{p['name']} | YepzTiming"
    desc = f"{p['name']}. " + (f"OE: {', '.join(oes[:4])}. " if oes else "") + "Factory-direct timing parts supply."
    body = f'''<div class="container page-head"><nav class="breadcrumbs"><a href="index.html">Home</a><span> / </span><a href="products.html">Products</a><span> / </span><a href="{cinfo[1]}">{e(cinfo[0])}</a><span> / </span><span>{e(p['sku'])}</span></nav></div>
<section class="block"><div class="container pd-layout">
<div class="pd-gallery">{gallery}</div>
<div><span class="pd-sku">{e(p['sku'])}</span><h1 class="pd-title">{e(p['name'])}</h1>
<p style="color:#666">{e(p.get('description',''))}</p>
<div class="pd-meta"><div><span>Part type</span><strong>{e(cinfo[0])}</strong></div><div><span>Vehicle</span><strong>{e(p['brand'])}</strong></div>
<div><span>Supply</span><strong>Factory direct</strong></div><div><span>Sourcing</span><strong>By OE number</strong></div></div>
<div class="pd-cta"><h3>Need this part or a cross reference?</h3><p>Send the OE number and quantity for a fast quotation.</p>
<a class="btn btn-primary" href="contact.html">Request a quote</a></div></div>
</div></section>
<section class="block soft"><div class="container">
<h2 class="pd-section-title">OE numbers</h2><div class="pd-components">{oe_html}</div>
{f'<h2 class="pd-section-title">Cross-reference numbers</h2><div class="pd-components">{xref_html}</div>' if xref_html else ''}
{f'<h2 class="pd-section-title">Kit components</h2><div class="pd-components">{comp_html}</div>' if comp_html else ''}
{f'<h2 class="pd-section-title">Specifications</h2><div class="pd-components">{spec_html}</div>' if spec_html else ''}
<h2 class="pd-section-title">Vehicle application</h2>
<div class="table-wrap"><table><thead><tr><th>Make</th><th>Model</th><th>Engine</th><th>Year</th></tr></thead><tbody>{rows}</tbody></table></div>
<p style="color:#666;margin-top:14px;font-size:0.9em">Fitment information is a guide only. Always confirm the OE number stamped on your original part before ordering.</p>
</div></section>'''
    wrap(fn, title, desc, body, active="products", schemas=[pschema],
         crumbs=[("index.html", "Home"), ("products.html", "Products"), (cinfo[1], cinfo[0]), ("", p["sku"])])


# ---------- category listing pages ----------
for key, (label, fn) in CATS.items():
    items = [p for p in products if p["category"] == key]
    cards = "".join(card(p) for p in items)
    desc = f"{label} for Asian, European and American vehicles. Factory-direct supply with OE-number matching."
    h1 = e(label)
    if key == "pulleys":
        h1 = "Timing pulleys and sprockets with accurate tooth geometry"
        desc = ("Timing belt pulleys, idler pulleys and timing chain sprockets with OE-matched tooth "
                "geometry for North & South American vehicles. Factory-direct supply with OE-number sourcing.")
    body = f'''<div class="container page-head"><nav class="breadcrumbs"><a href="index.html">Home</a><span> / </span><span>{e(label)}</span></nav>
<h1>{h1}</h1><p>{e(desc)}</p></div>
<section class="block"><div class="container">
<div class="card" style="margin-bottom:24px"><strong>References:</strong> {len(items)} &nbsp;|&nbsp; <strong>Sourcing:</strong> by OE number or vehicle application</div>
<div class="grid grid-4">{cards}</div></div></section>
<section class="block soft"><div class="container" style="text-align:center"><h2>Can't find your part number?</h2>
<p>Send us the OE number from the original component and we will confirm the match.</p><a class="btn btn-primary" href="contact.html">Request a part search</a></div></section>'''
    wrap(fn, f"{label} Manufacturer & Supplier | YepzTiming", desc, body, active="products",
         crumbs=[("index.html", "Home"), ("products.html", "Products"), ("", label)])


# ---------- products hub ----------
cards = "".join(card(p) for p in products)
body = f'''<div class="container page-head"><nav class="breadcrumbs"><a href="index.html">Home</a><span> / </span><span>Products</span></nav>
<h1>All products</h1><p>Browse the full range of timing kits, tensioners, pulleys and idlers. Source by OE number or vehicle application.</p></div>
<section class="block"><div class="container"><div class="grid grid-4">{cards}</div></div></section>'''
wrap("products.html", "All Timing Parts & OEM Supplier | YepzTiming",
     "Timing chain kits, belt kits, tensioners, pulleys and idlers for the global aftermarket.",
     body, active="products", crumbs=[("index.html", "Home"), ("", "Products")])


# ---------- sitemap rebuild ----------
loc_set = set()
for f in sorted(CONTENT.glob("*.json")):
    p = json.loads(f.read_text(encoding="utf-8"))
    loc_set.add(DOMAIN + "/" + detail_filename(p))
for _, fn in CATS.values():
    loc_set.add(DOMAIN + "/" + fn)
# preserve non-product URLs from existing sitemap, but drop stale/legacy links
sm = SITE / "sitemap.xml"
if sm.exists():
    for loc in re.findall(r"<loc>(.*?)</loc>", sm.read_text(encoding="utf-8")):
        # 排除旧格式详情页（已被 product-* 取代）、产品与分类页（上面已加），
        # 以及指向不存在页面的死链。
        if "/part-" in loc or "product-" in loc:
            continue
        if any(loc.endswith("/" + fn) for _, fn in CATS.values()):
            continue
        loc_set.add(loc)
# 只保留真实存在的静态页面 URL
loc_set = {
    loc for loc in loc_set
    if loc.rstrip("/") == DOMAIN.rstrip("/")
    or (SITE / loc.rstrip("/").split("/")[-1]).exists()
}
url_blocks = ""
for loc in sorted(loc_set):
    pri = "1.0" if loc.rstrip("/") == DOMAIN else ("0.7" if "/product-" in loc else "0.8")
    url_blocks += f"  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>{pri}</priority></url>\n"
sm.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + url_blocks + "</urlset>\n", encoding="utf-8")

# ---------- remove legacy part-*.html pages (superseded by product-*.html) ----------
legacy = list(SITE.glob("part-*.html"))
for f in legacy:
    f.unlink()
if legacy:
    print(f"Removed {len(legacy)} legacy part-*.html pages")

# ---------- copy uploaded media from CMS into live site ----------
# 后台上传/管理的产品图在发布到站点时自动加居中水印（源文件保持无水印，
# 保证重复构建不会叠加水印）。需要 Pillow：pip install Pillow。
try:
    from add_watermark import process_dir as _wm_process
    _HAS_WM = True
except Exception as _wm_err:
    _HAS_WM = False
    print("watermark disabled (Pillow unavailable):", _wm_err)

for sub in ("products", "uploads"):
    cms_media = ROOT / "assets" / sub
    if cms_media.exists():
        dst = SITE / "assets" / sub
        dst.mkdir(parents=True, exist_ok=True)
        for f in cms_media.iterdir():
            if not f.is_file():
                continue
            if _HAS_WM and f.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp", ".bmp"):
                # 只处理图片：加居中水印写到发布目录
                from add_watermark import add_watermark as _add_wm
                _add_wm(f, dst / f.name)
            else:
                shutil.copy2(f, dst / f.name)

# ---------- publish the admin UI into the site so /admin/ works ----------
admin_src = ROOT / "admin"
if admin_src.exists():
    admin_dst = SITE / "admin"
    admin_dst.mkdir(parents=True, exist_ok=True)
    for f in admin_src.iterdir():
        if f.is_file():
            shutil.copy2(f, admin_dst / f.name)

print(f"CMS build OK: {len(products)} products, {len(CATS)} categories, sitemap {len(loc_set)} URLs")
