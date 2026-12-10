# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('const fcTitle =')
print(text[pos-100:pos+800])
