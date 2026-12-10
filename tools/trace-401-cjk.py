# -*- coding: utf-8 -*-
import os
import re

cjk_pattern = re.compile(r'[\u4e00-\u9fff]+')
en_dir = '_site/en'

files_map = {}

for root, dirs, files in os.walk(en_dir):
    for f in files:
        if f.endswith('.html'):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as fp:
                lines = fp.readlines()
            for idx, line in enumerate(lines, 1):
                # 排除标准语言切换器里的 '中文' 以及 glossary / japan-engravings 中的合法行业对照词
                if '<a class="langswitch__link"' in line:
                    continue
                if 'glossary.html' in path or 'japan-engravings.html' in path:
                    continue
                matches = cjk_pattern.findall(line)
                if matches:
                    files_map.setdefault(path, []).append((idx, matches, line.strip()))

print(f"Total non-exempt files with CJK in _site/en: {len(files_map)}")
for p, items in files_map.items():
    print(f"\n{p} ({len(items)} lines):")
    for idx, m, text in items[:5]:
        print(f"  L{idx}: {m} => {text[:100]}")
