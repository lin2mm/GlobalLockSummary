# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

# 检查 lockPage 或相关的渲染模板
import re
print("Matches in build.mjs for '基准':")
for m in re.finditer(r'.{0,40}基准.{0,40}', text):
    print(" ", m.group(0))

print("\nMatches in build.mjs for '超薄':")
for m in re.finditer(r'.{0,40}超薄.{0,40}', text):
    print(" ", m.group(0))
