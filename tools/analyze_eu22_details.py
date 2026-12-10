import json

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

euro_items = [
    item for item in gallery
    if item['id'].startswith('EU') or item['id'].startswith('UK') or item['id'] in ['AU-40', 'AU-41']
]

print(f"Current euro_items in tools/generate-pages-full.py ({len(euro_items)}):")
for i, it in enumerate(euro_items):
    print(f"[{i+1}] ID: {it['id']:6s} Region: {it.get('region')} Block: {it.get('block')} Image: {it.get('image')} TitleZh: {it.get('title',{}).get('zh')}")

