import json

with open('content/site.json', 'r', encoding='utf-8') as f:
    site = json.load(f)

# Streamlined 6 top-level items
# 1. 设计路径 / Design Pipeline (leads to /site-map or design-guide)
# 2. 竞品对比 / Competitors (/competitors)
# 3. 锁型图库 / Lock Catalog (/index)
# 4. 现场实录 / Field Records (/field-issues)
# 5. 数据与来源 / Data & Sources (/data or /sources-confidence)
# 6. 反馈 / Feedback (#feedback)

new_nav_zh = [
    {
        "label": "设计路径 (7步)",
        "href": "/zh/site-map.html"
    },
    {
        "label": "竞品对比",
        "href": "/zh/competitors.html"
    },
    {
        "label": "锁型图库 (75)",
        "href": "zh/index.html"
    },
    {
        "label": "现场实录 (41)",
        "href": "zh/field-issues.html"
    },
    {
        "label": "数据与来源",
        "href": "/zh/sources-confidence.html"
    },
    {
        "label": "转接工具 (12)",
        "href": "zh/adapters.html"
    }
]

new_nav_en = [
    {
        "label": "Design Pipeline",
        "href": "/en/site-map.html"
    },
    {
        "label": "Competitors",
        "href": "/en/competitors.html"
    },
    {
        "label": "Lock Catalog (75)",
        "href": "en/index.html"
    },
    {
        "label": "Field Records (41)",
        "href": "en/field-issues.html"
    },
    {
        "label": "Data & Sources",
        "href": "/en/sources-confidence.html"
    },
    {
        "label": "Adapters (12)",
        "href": "en/adapters.html"
    }
]

site['navigation']['zh'] = new_nav_zh
site['navigation']['en'] = new_nav_en

with open('content/site.json', 'w', encoding='utf-8') as f:
    json.dump(site, f, indent=2, ensure_ascii=False)

print("Updated content/site.json navigation to 6 streamlined items!")
