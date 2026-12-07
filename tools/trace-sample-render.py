# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# 找到包含 "建议门缝间隙" 或 "实际安装案例" 的位置
print("Occurrences of 建议门缝间隙 in build.mjs:")
for m in re.finditer(r'.{0,50}建议门缝间隙.{0,50}', text):
    print(m.group(0))

print("\nOccurrences of 实际安装案例 in build.mjs:")
for m in re.finditer(r'.{0,50}实际安装案例.{0,50}', text):
    print(m.group(0))
