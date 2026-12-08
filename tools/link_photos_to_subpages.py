import os

product_photo_map = {
    "competitors-nuki-smart-lock-ultra": {
        "photo": "/assets/competitors/photos/nuki-smart-lock-ultra-front.webp",
        "alt_zh": "Nuki Smart Lock Ultra 实物官方图",
        "alt_en": "Nuki Smart Lock Ultra Authentic Product Photo",
        "caption_zh": "实物图：Nuki Smart Lock Ultra (来源: nuki.io 官方图, 许可未核实)",
        "caption_en": "Photo: Nuki Smart Lock Ultra (Source: nuki.io Official, License unverified)"
    },
    "competitors-switchbot-lock-pro": {
        "photo": "/assets/competitors/photos/switchbot-lock-pro-front.jpg",
        "alt_zh": "SwitchBot Lock Pro 实物官方图",
        "alt_en": "SwitchBot Lock Pro Authentic Product Photo",
        "caption_zh": "实物图：SwitchBot Lock Pro (来源: us.switch-bot.com 官方图, 许可未核实)",
        "caption_en": "Photo: SwitchBot Lock Pro (Source: us.switch-bot.com Official, License unverified)"
    },
    "competitors-yale-linus-l2": {
        "photo": "/assets/competitors/photos/yale-linus-l2-front.jpg",
        "alt_zh": "Yale Linus Smart Lock L2 官方授权产品图",
        "alt_en": "Yale Linus Smart Lock L2 Authorized Product Photo",
        "caption_zh": "实物图：Yale Linus L2 (来源: Yale Home UK 经销商图, 许可未核实)",
        "caption_en": "Photo: Yale Linus L2 (Source: Yale Home UK Distributor, License unverified)"
    },
    "competitors-tedee-pro": {
        "photo": "/assets/competitors/photos/tedee-pro-front.jpg",
        "alt_zh": "Tedee PRO 实物分销商产品图",
        "alt_en": "Tedee PRO Authorized Product Photo",
        "caption_zh": "实物图：Tedee PRO (来源: Orbita Digital 经销商图, 许可未核实)",
        "caption_en": "Photo: Tedee PRO (Source: Orbita Digital Distributor, License unverified)"
    },
    "competitors-tedee-go2": {
        "photo": "/assets/competitors/photos/tedee-go2-front.png",
        "alt_zh": "Tedee GO2 实物官方产品图",
        "alt_en": "Tedee GO2 Authentic Product Photo",
        "caption_zh": "实物图：Tedee GO2 (来源: tedee.me 官方图, 许可未核实)",
        "caption_en": "Photo: Tedee GO2 (Source: tedee.me Official, License unverified)"
    },
    "competitors-august-wifi": {
        "photo": "/assets/competitors/photos/august-wifi-front.webp",
        "alt_zh": "August Wi-Fi Smart Lock 实物分销图",
        "alt_en": "August Wi-Fi Smart Lock Product Photo",
        "caption_zh": "实物图：August Wi-Fi (来源: Newegg 经销商图, 许可未核实)",
        "caption_en": "Photo: August Wi-Fi (Source: Newegg Distributor, License unverified)"
    },
    "competitors-danalock-v3": {
        "photo": "/assets/competitors/photos/danalock-v3-front.jpg",
        "alt_zh": "Danalock V3 实物分销图",
        "alt_en": "Danalock V3 Product Photo",
        "caption_zh": "实物图：Danalock V3 (来源: SmartHomeGadgets 经销商图, 许可未核实)",
        "caption_en": "Photo: Danalock V3 (Source: SmartHomeGadgets Distributor, License unverified)"
    },
    "competitors-level-bolt": {
        "photo": "/assets/competitors/photos/level-bolt-front.jpg",
        "alt_zh": "Level Bolt 实物分销图",
        "alt_en": "Level Bolt Product Photo",
        "caption_zh": "实物图：Level Bolt (来源: Amazon 经销商图, 许可未核实)",
        "caption_en": "Photo: Level Bolt (Source: Amazon Distributor, License unverified)"
    },
    "competitors-loqed-touch": {
        "photo": "/assets/competitors/photos/loqed-touch-front.jpg",
        "alt_zh": "LOQED Touch 实物官方图",
        "alt_en": "LOQED Touch Authentic Product Photo",
        "caption_zh": "实物图：LOQED Touch (来源: loqed.com 官方图, 许可未核实)",
        "caption_en": "Photo: LOQED Touch (Source: loqed.com Official, License unverified)"
    }
}

for slug, meta in product_photo_map.items():
    for lang, is_zh in [("zh", True), ("en", False)]:
        p = f"content/pages/{lang}/{slug}.md"
        if os.path.exists(p):
            with open(p, "r", encoding="utf-8") as f:
                c = f.read()
            img_html = f"""
<div class="competitor-photo-card" style="margin: 1.5rem 0; text-align: center; background: #ffffff; padding: 1rem; border: 1px solid #e2e8f0; border-radius: 8px;">
  <img src="{meta['photo']}" alt="{meta['alt_zh'] if is_zh else meta['alt_en']}" style="max-height: 280px; width: auto; object-fit: contain; border-radius: 4px;" />
  <div style="font-size: 0.8rem; color: #64748b; margin-top: 8px;">{meta['caption_zh'] if is_zh else meta['caption_en']}</div>
</div>
"""
            if meta['photo'] not in c:
                # Append at top or after header
                lines = c.split("\n")
                # find first empty line after frontmatter or header
                idx = 0
                for i, l in enumerate(lines):
                    if l.startswith("# "):
                        idx = i + 1
                        break
                lines.insert(idx, "\n" + img_html + "\n")
                with open(p, "w", encoding="utf-8") as f:
                    f.write("\n".join(lines))

print("Injected photos after H1 for all 9 products.")
