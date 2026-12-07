# -*- coding: utf-8 -*-
with open('_site/en/locks/jp-miwa-case.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

import re
cjk = re.compile(r'[\u4e00-\u9fff]+')

print("All lines with CJK in _site/en/locks/jp-miwa-case.html:")
for i, line in enumerate(lines, 1):
    m = cjk.findall(line)
    # 忽略纯语言切换器与已知日文刻印标识
    if m and m != ['中文'] and not ('フロント刻印' in line and len(m) <= 2):
        print(f"L{i}: {m} => {line.strip()[:110]}")
