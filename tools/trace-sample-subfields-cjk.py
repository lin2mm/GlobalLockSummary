# -*- coding: utf-8 -*-
with open('_site/en/locks/euro-cylinder-mortise.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

import re
cjk = re.compile(r'[\u4e00-\u9fff]+')

print("Sample lines with CJK in _site/en/locks/euro-cylinder-mortise.html:")
count = 0
for i, line in enumerate(lines, 1):
    m = cjk.findall(line)
    if m and m != ['中文']:
        print(f"L{i}: {m[:4]} => {line.strip()[:100]}")
        count += 1
        if count >= 15:
            break
