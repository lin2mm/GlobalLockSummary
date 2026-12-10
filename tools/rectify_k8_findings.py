import json

# 1. Update gallery.json FIND-01 (US-27 and US-28)
with open("content/catalog/gallery.json", "r", encoding="utf-8") as f:
    gallery = json.load(f)

for item in gallery:
    if item.get("id") in ["US-27", "US-28"]:
        item["architectureNote"] = "待核: 参数相同, 来源未核实 (ANSI A156.36 标准死锁)"
        item["status"] = "待核"

with open("content/catalog/gallery.json", "w", encoding="utf-8") as f:
    json.dump(gallery, f, indent=2, ensure_ascii=False)

# 2. Update site.json copyright policy
with open("content/site.json", "r", encoding="utf-8") as f:
    site = json.load(f)

site["copyright_zh"] = "本站自有文字、图表与原创工程数据采用 CC BY 4.0 许可协议；第三方商标、产品实拍与官方文档权利归原权利人所有，不适用本站 CC BY 4.0。"
site["copyright_en"] = "Original text, diagrams, and site engineering datasets are licensed under CC BY 4.0. Third-party trademarks, product photos, and official documents remain the property of their respective owners and are not covered by CC BY 4.0."

with open("content/site.json", "w", encoding="utf-8") as f:
    json.dump(site, f, indent=2, ensure_ascii=False)

print("Updated gallery.json FIND-01 notes and site.json CC BY 4.0 scope.")
