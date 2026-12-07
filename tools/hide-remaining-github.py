# -*- coding: utf-8 -*-
import os

# 1. 替换 lock-families 中 3 个存量 issues 链接为 #feedback
for fam in ['au-deadlatch.json', 'jp-miwa-case.json', 'padlock-hasppad.json']:
    p = os.path.join('content/catalog/lock-families', fam)
    with open(p, 'r', encoding='utf-8') as f:
        text = f.read()
    text = text.replace('https://github.com/lin2mm/GlobalLockSummary/issues', '#feedback')
    with open(p, 'w', encoding='utf-8') as f:
        f.write(text)

# 2. 替换 content/site.json 中的 repository 与 issues 链接
with open('content/site.json', 'r', encoding='utf-8') as f:
    site_json = f.read()

site_json = site_json.replace('https://github.com/lin2mm/GlobalLockSummary/issues', '#feedback')
site_json = site_json.replace('https://github.com/lin2mm/GlobalLockSummary', 'https://globallocksummary.pages.dev')

with open('content/site.json', 'w', encoding='utf-8') as f:
    f.write(site_json)

# 3. 替换 build.mjs 中 data/catalog.json 的 source 字段
with open('build.mjs', 'r', encoding='utf-8') as f:
    build_mjs = f.read()

build_mjs = build_mjs.replace('source: site.urls.repository,', 'source: BASE_URL,')
with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(build_mjs)

print("Cleaned all remaining GitHub references!")
