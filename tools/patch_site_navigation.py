import json

with open('content/site.json', 'r', encoding='utf-8') as fp:
    site = json.load(fp)

# Check zh nav
zh_nav = site.get('navigation', {}).get('zh', [])
# Add "工程师设计要点" -> "/zh/design-guide.html" as second item
new_zh_item = {"label": "工程师设计要点", "href": "/zh/design-guide.html"}
new_en_item = {"label": "Design Guide", "href": "/en/design-guide.html"}

# Filter if already exists
zh_nav = [x for x in zh_nav if 'design-guide' not in x['href']]
en_nav = [x for x in site.get('navigation', {}).get('en', []) if 'design-guide' not in x['href']]

# Insert at index 1 (right after Lock Catalog)
zh_nav.insert(1, new_zh_item)
en_nav.insert(1, new_en_item)

# Also ensure "来源与可信度" is accessible or retained
sources_zh = {"label": "来源与可信度", "href": "/zh/sources-confidence.html"}
sources_en = {"label": "Sources & Confidence", "href": "/en/sources-confidence.html"}

if not any('sources-confidence' in x['href'] for x in zh_nav):
    zh_nav.append(sources_zh)
if not any('sources-confidence' in x['href'] for x in en_nav):
    en_nav.append(sources_en)

site['navigation']['zh'] = zh_nav
site['navigation']['en'] = en_nav

with open('content/site.json', 'w', encoding='utf-8') as fp:
    json.dump(site, fp, indent=2, ensure_ascii=False)

print("Updated content/site.json navigation with 工程师设计要点 and Sources!")
