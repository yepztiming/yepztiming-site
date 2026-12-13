"""统一替换所有页面的顶部导航：6 项全平铺 + EN/ES/PT 三语切换入口。"""
from pathlib import Path
import re

SITE = Path("yepzparts-site")


def active_for(name: str) -> str:
    if name == "index.html":
        return "home"
    if name == "products.html":
        return "products"
    if name.startswith(("timing-", "product-", "part-", "tensioners", "idlers", "pulleys")):
        return "products"
    if name == "fitment.html":
        return "fitment"
    if name == "about.html":
        return "about"
    if name == "faq.html":
        return "faq"
    if name == "contact.html":
        return "contact"
    return ""


# 用户指定的平铺菜单项
NAV_ITEMS = [
    ("index.html", "Home", "home"),
    ("about.html", "About Us", "about"),
    ("products.html", "Products", "products"),
    ("fitment.html", "OE / Fitment", "fitment"),
    ("faq.html", "FAQ", "faq"),
    ("contact.html", "Contact Us", "contact"),
]


# Products 下拉里的具体产品分类
PRODUCT_SUBMENU = [
    ("timing-chain-kits.html", "Timing Chain Kits"),
    ("timing-belt-kits.html", "Timing Belt Kits"),
    ("tensioners.html", "Belt Tensioners"),
    ("idlers.html", "Idler Pulleys"),
    ("pulleys.html", "Timing Pulleys & Sprockets"),
    ("products.html", "All Products"),
]


def header(active: str) -> str:
    links = []
    for href, label, key in NAV_ITEMS:
        cls = ' class="active"' if key == active else ""
        if key == "products":
            # Products 作为平铺的一项，但鼠标悬停时展开具体分类下拉
            dd = "\n          ".join(
                f'<a href="{h}">{l}</a>' for h, l in PRODUCT_SUBMENU
            )
            parent_cls = "nav-parent active" if active == "products" else "nav-parent"
            links.append(f'''<div class="nav-group">
        <a href="{href}" class="{parent_cls}">{label} <span class="caret">&#9662;</span></a>
        <div class="nav-dropdown">
          {dd}
        </div>
      </div>''')
        else:
            links.append(f'<a href="{href}"{cls}>{label}</a>')
    nav = "\n      ".join(links)
    return f'''<header class="site-header">
  <div class="container header-inner">
    <a class="brand" href="index.html" aria-label="YepzTiming home">
      <img src="assets/yepztiming-logo.png" alt="YepzTiming logo" width="96" height="69">
    </a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="primary-nav"><span class="hamburger">&#9776;</span> Menu</button>
    <nav class="nav" id="primary-nav" aria-label="Primary navigation">
      {nav}
      <span class="lang-switch" aria-label="Language">
        <button type="button" class="lang-btn is-active" data-lang="en" aria-pressed="true">EN</button>
        <span class="lang-sep">/</span>
        <button type="button" class="lang-btn" data-lang="es" aria-pressed="false">ES</button>
        <span class="lang-sep">/</span>
        <button type="button" class="lang-btn" data-lang="pt" aria-pressed="false">PT</button>
      </span>
    </nav>
  </div>
</header>'''


count = 0
for f in sorted(SITE.glob("*.html")):
    html = f.read_text(encoding="utf-8")
    new_header = header(active_for(f.name))
    updated, n = re.subn(r"<header class=\"site-header\">.*?</header>", new_header, html, flags=re.S)
    if n:
        # inject i18n script once, before </body>
        if "assets/i18n.js" not in updated:
            updated = updated.replace("</body>", '<script src="assets/i18n.js" defer></script>\n</body>')
        f.write_text(updated, encoding="utf-8")
        count += 1

print(f"Unified flat navigation + language switch in {count} pages")

# 重新生成后自动回填公司真实联系信息（页脚/结构化数据/联系页/关于页）
try:
    import fill_company_info
except Exception as _e:
    print("company info fill skipped:", _e)
