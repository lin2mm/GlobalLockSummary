# -*- coding: utf-8 -*-
import os
import json
import re

content_families_dir = 'content/catalog/lock-families'
cjk = re.compile(r'[\u4e00-\u9fff]')

leaks = []
for f in os.listdir(content_families_dir):
    if f.endswith('.json'):
        p = os.path.join(content_families_dir, f)
        with open(p, 'r', encoding='utf-8') as fp:
            doc = json.load(fp)
            
        def walk(val, path):
            if isinstance(val, dict):
                # 检查是否是双语字典但漏了 en
                if 'zh' in val and 'en' not in val:
                    leaks.append((f, path, val['zh']))
                for k, v in val.items():
                    if k != 'zh': # 只要不是纯中文分支
                        walk(v, f"{path}.{k}")
            elif isinstance(val, list):
                for idx, item in enumerate(val):
                    walk(item, f"{path}[{idx}]")
            elif isinstance(val, str):
                # 如果这个字段在非 zh 路径下包含中文
                if not path.endswith('.zh') and cjk.search(val):
                    leaks.append((f, path, val))

        walk(doc, 'root')

print(f"Total non-zh fields with CJK in lock-families: {len(leaks)}")
for f, path, val in leaks[:15]:
    print(f"  {f} -> {path}: {str(val)[:80]}")
