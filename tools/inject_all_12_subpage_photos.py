import os

photos_info = {
    "competitors-nuki-3": {
        "photo": "/assets/competitors/photos/nuki-3-front.jpg",
        "alt_zh": "Nuki Smart Lock 3.0 实物图",
        "alt_en": "Nuki Smart Lock 3.0 Photo",
        "caption_zh": "实物图：Nuki Smart Lock 3.0 (来源: eBay实拍, 许可未核实)",
        "caption_en": "Photo: Nuki Smart Lock 3.0 (Source: eBay Authentic, License unverified)"
    },
    "competitors-nuki-4-pro": {
        "photo": "/assets/competitors/photos/nuki-4-pro-front.jpg",
        "alt_zh": "Nuki Smart Lock 4.0 Pro 官方经销商产品图",
        "alt_en": "Nuki Smart Lock 4.0 Pro Photo",
        "caption_zh": "实物图：Nuki Smart Lock 4.0 Pro (来源: Home2Link 经销商图, 许可未核实)",
        "caption_en": "Photo: Nuki Smart Lock 4.0 Pro (Source: Home2Link Distributor, License unverified)"
    },
    "competitors-tedee-go": {
        "photo": "/assets/competitors/photos/tedee-go-front.jpg",
        "alt_zh": "Tedee GO 官方经销商产品图",
        "alt_en": "Tedee GO Photo",
        "caption_zh": "实物图：Tedee GO (来源: Amazon IT 经销商图, 许可未核实)",
        "caption_en": "Photo: Tedee GO (Source: Amazon IT Distributor, License unverified)"
    }
}

for slug, meta in photos_info.items():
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
                lines = c.split("\n")
                idx = 0
                for i, l in enumerate(lines):
                    if "</p>" in l or "</div>" in l:
                        idx = i + 1
                        break
                lines.insert(idx, "\n" + img_html + "\n")
                with open(p, "w", encoding="utf-8") as f:
                    f.write("\n".join(lines))

print("Injected photos for Nuki 3, Nuki 4 Pro, and Tedee GO.")
