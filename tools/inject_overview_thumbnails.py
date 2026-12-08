import re

thumbs = [
    ("august-wifi", "/assets/competitors/photos/august-wifi-front.webp", "August Wi-Fi", "/zh/competitors-august-wifi"),
    ("danalock-v3", "/assets/competitors/photos/danalock-v3-front.jpg", "Danalock V3", "/zh/competitors-danalock-v3"),
    ("level-bolt", "/assets/competitors/photos/level-bolt-front.jpg", "Level Bolt", "/zh/competitors-level-bolt"),
    ("loqed-touch", "/assets/competitors/photos/loqed-touch-front.jpg", "LOQED Touch", "/zh/competitors-loqed-touch"),
    ("nuki-3", "/assets/competitors/photos/nuki-3-front.jpg", "Nuki 3.0", "/zh/competitors-nuki-3"),
    ("nuki-4-pro", "/assets/competitors/photos/nuki-4-pro-front.jpg", "Nuki 4.0 Pro", "/zh/competitors-nuki-4-pro"),
    ("nuki-smart-lock-ultra", "/assets/competitors/photos/nuki-smart-lock-ultra-front.webp", "Nuki Ultra", "/zh/competitors-nuki-smart-lock-ultra"),
    ("switchbot-lock-pro", "/assets/competitors/photos/switchbot-lock-pro-front.jpg", "SwitchBot Pro", "/zh/competitors-switchbot-lock-pro"),
    ("tedee-go", "/assets/competitors/photos/tedee-go-front.jpg", "Tedee GO", "/zh/competitors-tedee-go"),
    ("tedee-go2", "/assets/competitors/photos/tedee-go2-front.png", "Tedee GO2", "/zh/competitors-tedee-go2"),
    ("tedee-pro", "/assets/competitors/photos/tedee-pro-front.jpg", "Tedee PRO", "/zh/competitors-tedee-pro"),
    ("yale-linus-l2", "/assets/competitors/photos/yale-linus-l2-front.jpg", "Yale Linus L2", "/zh/competitors-yale-linus-l2")
]

for lang, is_zh in [("zh", True), ("en", False)]:
    p = f"content/pages/{lang}/competitors.md"
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()

    cards_html = f"""
## 12 款主流竞品实物图鉴与直达 (Product Packshots Gallery)

<div class="competitor-grid-cards" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 16px; margin: 20px 0;">
"""
    for key, img, name, href in thumbs:
        localized_href = href if is_zh else href.replace("/zh/", "/en/")
        cards_html += f"""  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="{localized_href}" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="{img}" alt="{name}" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">{name}</div>
      <div style="font-size: 0.72rem; color: #64748b;">{'实物图 · 许可未核实' if is_zh else 'Authentic Photo · Unverified'}</div>
    </a>
  </div>\n"""
    cards_html += "</div>\n\n"

    target_anchor = '<div style="overflow-x: auto; margin-bottom: 24px;">'
    if "competitor-grid-cards" not in c and target_anchor in c:
        c = c.replace(target_anchor, cards_html + target_anchor, 1)
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)

print("Injected thumbnail gallery into competitors overview tables.")
