import json

with open('content/site.json', 'r', encoding='utf-8') as fp:
    site = json.load(fp)

zh_nav = site.get('navigation', {}).get('zh', [])
en_nav = site.get('navigation', {}).get('en', [])

# Add "竞品对比" -> "/zh/competitors.html"
comp_zh = {"label": "竞品对比", "href": "/zh/competitors.html"}
comp_en = {"label": "Competitors", "href": "/en/competitors.html"}

# Filter existing
zh_nav = [x for x in zh_nav if 'competitors' not in x['href']]
en_nav = [x for x in en_nav if 'competitors' not in x['href']]

# Insert at index 2 (after 锁型总览, 工程师设计要点)
zh_nav.insert(2, comp_zh)
en_nav.insert(2, comp_en)

site['navigation']['zh'] = zh_nav
site['navigation']['en'] = en_nav

with open('content/site.json', 'w', encoding='utf-8') as fp:
    json.dump(site, fp, indent=2, ensure_ascii=False)

print("Updated site.json with Competitors in top navigation!")
