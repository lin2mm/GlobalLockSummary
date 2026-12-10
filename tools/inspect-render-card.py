# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

start_pos = text.find('function renderGalleryCard(')
end_pos = text.find('function galleryFragment(', start_pos)
print(text[start_pos:end_pos])
