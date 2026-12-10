# -*- coding: utf-8 -*-
import os
import re

content_families_dir = 'content/catalog/lock-families'
cjk = re.compile(r'[\u4e00-\u9fff]')

count = 0
for f in os.listdir(content_families_dir):
    if f.endswith('.json'):
        p = os.path.join(content_families_dir, f)
        with open(p, 'r', encoding='utf-8') as fp:
            text = fp.read()
        import json
        doc = json.loads(text)
        meas = doc.get('measurements', [])
        for m in meas:
            for field in ['typical', 'tolerance', 'how']:
                val = m.get(field)
                if isinstance(val, dict):
                    if 'zh' in val and 'en' not in val:
                        print(f"Missing en: {f} -> {m.get('key')}.{field} = {val['zh']}")
                        count += 1
                elif isinstance(val, str) and cjk.search(val):
                    print(f"String with CJK: {f} -> {m.get('key')}.{field} = {val}")
                    count += 1

print(f"Total measurement field CJK leaks: {count}")
