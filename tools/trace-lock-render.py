# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# 找到 renderLockCard 或 renderLock 或类似函数
funcs = re.findall(r'function\s+([a-zA-Z0-9_]+)\s*\([^)]*\)', text)
for fn in funcs:
    if 'lock' in fn.lower() or 'card' in fn.lower() or 'gallery' in fn.lower():
        print("Found function:", fn)
