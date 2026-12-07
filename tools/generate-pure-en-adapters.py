import re

file_path = 'content/pages/en/adapters.md'

adapters_en = [
    {
        "id": "adp-04",
        "lock_url": "/en/locks/us-deadbolt.html",
        "title": "ANSI Deadbolt Universal Stepped Flat/Cross Tailpiece Cam",
        "img": "/assets/img/tier2_product/us-deadbolt-latch.jpg",
        "badge": "ADP-04 · VERIFIED",
        "region": "North America (US/CA)",
        "tag1": "⌖ Slot Width 2.2mm / 4.5mm",
        "tag2": "🔩 Aviation 6061-T6 Al"
    },
    {
        "id": "adp-06",
        "lock_url": "/en/locks/euro-cylinder-mortise.html",
        "title": "Euro Profile Dual-Clutch Slim Key Clamp Adapter",
        "img": "/assets/img/indigenous/de-gefahrenfunktion.jpg",
        "badge": "ADP-06 · VERIFIED",
        "region": "Continental Europe (DACH / FR / ES)",
        "tag1": "⌖ Key Blade Depth 18mm",
        "tag2": "🔩 CNC Anodized Al"
    },
    {
        "id": "adp-03",
        "lock_url": "/en/locks/jp-miwa-case.html",
        "title": "Japan MIWA B5 Anti-Pinch Thumbturn Sloped Gripper",
        "img": "/assets/img/indigenous/jp-thumbturn.jpg",
        "badge": "ADP-03 · VERIFIED",
        "region": "Japan (JP - MIWA / GOAL)",
        "tag1": "⌖ Bore Width 24.2 ±0.1mm",
        "tag2": "🔩 Precision POM"
    },
    {
        "id": "adp-07",
        "lock_url": "/en/locks/us-deadbolt.html",
        "title": "Adjustable Stainless Steel Strike Box Shim & Spacer Set",
        "img": "/assets/img/pitfalls/strike-plate-offset-binding.jpg",
        "badge": "ADP-07 · VERIFIED",
        "region": "Global Universal Field Fit",
        "tag1": "⌖ Thickness 0.5 / 1.0 / 1.5mm",
        "tag2": "🔩 SUS304 Stainless Steel"
    },
    {
        "id": "adp-05",
        "lock_url": "/en/locks/au-deadlatch.html",
        "title": "Lockwood 001 / 355 Teardrop Knob Chuck Gripper",
        "img": "/assets/img/hero/hero-anz-lockwood001.jpg",
        "badge": "ADP-05 · VERIFIED",
        "region": "Australia & New Zealand (AU/NZ)",
        "tag1": "⌖ Teardrop Bore 48x34mm",
        "tag2": "🔩 Reinforced PA66-GF30"
    },
    {
        "id": "adp-01",
        "lock_url": "/en/locks/euro-cylinder-mortise.html",
        "title": "7mm to 8mm Slotted Square Spindle Adapter Sleeve",
        "img": "/assets/img/tools/adapter-7to8mm.png",
        "badge": "ADP-01 · VERIFIED",
        "region": "Western Europe (France / NF)",
        "tag1": "⌖ ID 7mm / OD 8mm",
        "tag2": "🔩 Zinc-Plated Steel"
    },
    {
        "id": "adp-02",
        "lock_url": "/en/locks/euro-cylinder-mortise.html",
        "title": "8mm to 9mm DIN 18273 Fire Panic Spindle Sleeve",
        "img": "/assets/img/tools/adapter-7to8mm.png",
        "badge": "ADP-02 · VERIFIED",
        "region": "Germany / Austria / Switzerland (DIN)",
        "tag1": "⌖ ID 8mm / OD 9mm",
        "tag2": "🔩 Quenched Carbon Steel"
    },
    {
        "id": "adp-08",
        "lock_url": "/en/locks/sg-metal-gate-lock.html",
        "title": "Thin Plywood Door Anti-Crush Through-Bolt Escutcheon",
        "img": "/assets/img/pitfalls/singapore-gate-clash.jpg",
        "badge": "ADP-08 · VERIFIED",
        "region": "Latin America & Southeast Asia (LATAM / SEA)",
        "tag1": "⌖ ID 54mm / OD 65mm",
        "tag2": "🔩 Stamped Carbon Steel"
    },
    {
        "id": "adp-09",
        "lock_url": "/en/locks/kr-pushpull-mortise.html",
        "title": "Multipoint Lift-to-Lock Torque Pre-load Assist Spring",
        "img": "/assets/img/tools/adapter-7to8mm.png",
        "badge": "ADP-09 · VERIFIED",
        "region": "Europe & UK (PVC-U & Composite Doors)",
        "tag1": "⌖ Pre-load Torque 1.2 N·m",
        "tag2": "🔩 65Mn Spring Steel"
    },
    {
        "id": "adp-10",
        "lock_url": "/en/locks/us-mortise.html",
        "title": "Retrofit Escutcheon Oversized Metal Cover Plate",
        "img": "/assets/img/hero/hero-anz-lockwood001.jpg",
        "badge": "ADP-10 · VERIFIED",
        "region": "Oceania & UK (Lockwood / Whitco)",
        "tag1": "⌖ Cover Dimensions 260x65mm",
        "tag2": "🔩 Brushed SUS304 Steel"
    },
    {
        "id": "adp-11",
        "lock_url": "/en/locks/euro-cylinder-mortise.html",
        "title": "Ultra-Thick Door Pre-grooved Long Spindle & Breakable Bolts",
        "img": "/assets/img/hero/hero-na-deadbolt.png",
        "badge": "ADP-11 · VERIFIED",
        "region": "Middle East GCC & Europe (Thick Doors 70~100mm)",
        "tag1": "⌖ Door Thickness 70-110mm",
        "tag2": "🔩 45# Medium Carbon Steel"
    },
    {
        "id": "adp-12",
        "lock_url": "/en/locks/uk-5-lever-mortice.html",
        "title": "3D Cantilever Adjustable Door Sensor Offset Bracket",
        "img": "/assets/img/pitfalls/singapore-gate-clash.jpg",
        "badge": "ADP-12 · VERIFIED",
        "region": "Global (Composite & Rebated Doors)",
        "tag1": "⌖ Cantilever Offset 10-35mm",
        "tag2": "🔩 Fire-Retardant ABS+PC"
    }
]

header = """---
title: "Global Smart Lock Retrofit Standard Hardware Adapters & BOM"
slug: "adapters.html"
lang: "en"
---

# Hardware Adapters & BOM Gallery

Verified hardware adapters and engineering BOM for global smart lock retrofit.

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0 28px;">
"""

cards_html = []
for adp in adapters_en:
    c = f"""  <div class="gallery-card" id="{adp['id']}" style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); display: flex; flex-direction: column;">
    <div style="height: 140px; background: #f8fafc; overflow: hidden; position: relative;">
      <a href="{adp['lock_url']}" style="display: block; width: 100%; height: 100%; cursor: pointer;" title="{adp['title']}">
        <img src="{adp['img']}" alt="{adp['title']}" style="width: 100%; height: 100%; object-fit: contain; padding: 6px; background: #f8fafc;" loading="lazy" />
      </a>
      <span style="position: absolute; top: 8px; left: 8px; background: #0f172a; color: #fff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">{adp['badge']}</span>
      <span style="position: absolute; bottom: 8px; right: 8px; background: rgba(15,23,42,0.85); color: #cbd5e1; font-size: 0.68rem; padding: 2px 6px; border-radius: 2px;">{adp['region']}</span>
    </div>
    <div style="padding: 12px 14px; flex: 1; display: flex; flex-direction: column;">
      <h3 style="margin: 0 0 8px; font-size: 0.98rem; line-height: 1.35; font-weight: 700; color: #0f172a;">
        <a href="{adp['lock_url']}" style="color: inherit; text-decoration: none;">{adp['title']}</a>
      </h3>
      <div style="display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 8px;">
        <span style="font-size: 0.70rem; background: #f1f5f9; color: #334155; padding: 2px 6px; border-radius: 3px; font-weight: 600;">{adp['tag1']}</span>
        <span style="font-size: 0.70rem; background: #f1f5f9; color: #334155; padding: 2px 6px; border-radius: 3px; font-weight: 600;">{adp['tag2']}</span>
      </div>
      <div style="margin-top: auto; padding-top: 8px; border-top: 1px dashed #e2e8f0; display: flex; justify-content: flex-end;">
        <a href="{adp['lock_url']}" style="font-size: 0.76rem; font-weight: 700; color: #0B1D47; text-decoration: none;">View Lock Family →</a>
      </div>
    </div>
  </div>"""
    cards_html.append(c)

full_content = header + "\n\n".join(cards_html) + "\n</div>\n"

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(full_content)

print(f"Generated pure English {file_path} with 12 cards!")
