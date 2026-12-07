# -*- coding: utf-8 -*-
import json
import re

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

cjk = re.compile(r'[\u4e00-\u9fff]')

print(f"Total items in gallery.json: {len(items)}")

sample = items[0]
print("Top-level keys in an item:")
for k in sample:
    val = sample[k]
    val_str = str(val)[:40]
    print(f"  {k}: {type(val).__name__} = {val_str}")

# 统计哪些字段在英文页面渲染时使用了非中英字典格式（即直接存了中文单值）
single_val_cjk_keys = set()
for item in items:
    for k, v in item.items():
        if isinstance(v, str) and cjk.search(v):
            single_val_cjk_keys.add(k)
        elif isinstance(v, list):
            for elem in v:
                if isinstance(elem, str) and cjk.search(elem):
                    single_val_cjk_keys.add(f"{k}[]")

print("\nFields containing raw CJK without bilingual object {en, zh}:")
for k in sorted(single_val_cjk_keys):
    print(" ", k)
