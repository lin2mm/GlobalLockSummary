# -*- coding: utf-8 -*-
import json

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    items = json.load(f)

for item in items:
    if item.get('id') == 'SG-03':
        item['title']['en'] = "Rim Digital Lock — Yale YDR3110A"

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(items, f, ensure_ascii=False, indent=2)

print("Fixed SG-03 title.en!")
