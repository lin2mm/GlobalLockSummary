# -*- coding: utf-8 -*-
with open('_site/en/locks/jp-miwa-case.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

import re
cjk = re.compile(r'[\u4e00-\u9fff]+')

print("Sample lines with CJK in _site/en/locks/jp-miwa-case.html:")
count = 0
for i, line in enumerate(lines, 1):
    matches = cjk.findall(line)
    if matches and '中文' not in matches and 'フロント刻印' not in line:
        print(f"L{i}: {matches[:5]} => {line.strip()[:100]}")
        count += 1
        if count >= 10:
            break
