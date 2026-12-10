# -*- coding: utf-8 -*-
with open('_site/en/locks/jp-miwa-case.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.finditer(r'.{0,40}日式超薄锁体间隙.{0,40}', text)
for m in matches:
    print(m.group(0))

print("\nWhere is this string located in the workspace?")
import subprocess
out = subprocess.check_output(['grep', '-rn', '日式超薄锁体间隙', 'content', 'src', 'build.mjs']).decode('utf-8')
print(out)
