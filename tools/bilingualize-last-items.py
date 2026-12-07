# -*- coding: utf-8 -*-
import json

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

for item in items:
    # 修复 status
    if item.get('status') == '主流基准 (Mainstream Benchmark)':
        item['statusZh'] = '主流基准'
        item['statusEn'] = 'Mainstream Benchmark'
    elif item.get('status') == '非主流/小众 (Niche)':
        item['statusZh'] = '非主流/小众'
        item['statusEn'] = 'Niche'
        
    # 修复 title.en
    t = item.get('title')
    if isinstance(t, dict):
        en_t = t.get('en', '')
        if '或' in en_t:
            t['en'] = en_t.replace('或', ' / ')
        if '数字锁' in en_t:
            t['en'] = en_t.replace('数字锁', 'Digital Lock')
        if '数字' in en_t:
            t['en'] = en_t.replace('数字', 'Digital ')

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print("Purged final CJK substrings from gallery.json!")
