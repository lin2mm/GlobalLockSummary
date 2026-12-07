# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.finditer(r'.{0,40}fc\.title.{0,40}', text)
for m in matches:
    print(m.group(0))

print("fc.description matches:")
for m in re.finditer(r'.{0,40}fc\.description.{0,40}', text) :
    print(m.group(0))
