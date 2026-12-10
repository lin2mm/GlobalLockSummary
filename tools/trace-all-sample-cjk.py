# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

start_pos = text.find('function lockPage(')
end_pos = text.find('return layout({', start_pos)
lock_fn = text[start_pos:end_pos]

import re
# 查找 lockPage 内部的中文常量字符串
chinese_strings = re.findall(r'[\'"`][^\'"`]*[\u4e00-\u9fff][^\'"`]*[\'"`]', lock_fn)
print(f"Total Chinese string literals in lockPage: {len(chinese_strings)}")
for s in set(chinese_strings):
    print(" ", s[:80])
