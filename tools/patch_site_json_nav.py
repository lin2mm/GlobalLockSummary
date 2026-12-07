import json

with open("content/site.json", "r", encoding="utf-8") as f:
    site = json.load(f)

# Clean hardcoded numbers from navigation labels
site["navigation"]["zh"] = [
    { "label": "设计路径", "href": "/zh/site-map.html" },
    { "label": "竞品对比", "href": "/zh/competitors.html" },
    { "label": "锁型图库", "href": "/zh/index.html" },
    { "label": "现场实录", "href": "/zh/field-issues.html" },
    { "label": "数据与来源", "href": "/zh/sources-confidence.html" },
    { "label": "转接工具", "href": "/zh/adapters.html" }
]

site["navigation"]["en"] = [
    { "label": "Design Pipeline", "href": "/en/site-map.html" },
    { "label": "Competitors", "href": "/en/competitors.html" },
    { "label": "Lock Catalog", "href": "/en/index.html" },
    { "label": "Field Records", "href": "/en/field-issues.html" },
    { "label": "Data & Sources", "href": "/en/sources-confidence.html" },
    { "label": "Adapters", "href": "/en/adapters.html" }
]

with open("content/site.json", "w", encoding="utf-8") as f:
    json.dump(site, f, indent=2, ensure_ascii=False)

print("Cleaned site.json navigation labels to be purely dynamic")
