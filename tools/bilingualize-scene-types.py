# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/installation-cases.json', 'r', encoding='utf-8') as f:
    cases = json.load(f)

cjk = re.compile(r'[\u4e00-\u9fff]')

for c in cases:
    st = c.get('sceneType')
    if isinstance(st, str) and cjk.search(st):
        c['sceneTypeZh'] = st
        c['sceneTypeEn'] = "Standard Field Installation Case"

with open('content/catalog/installation-cases.json', 'w', encoding='utf-8') as f:
    json.dump(cases, f, ensure_ascii=False, indent=2)

print("Updated sceneType in installation-cases.json!")
