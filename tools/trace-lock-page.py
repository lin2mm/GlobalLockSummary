# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

start_pos = text.find('function lockPage(')
end_pos = text.find('function renderFitCheckWidget(', start_pos)
print(text[start_pos:start_pos+2500])
