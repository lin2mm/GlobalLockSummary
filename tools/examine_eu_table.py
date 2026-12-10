import json

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

# Let's inspect the 22 items currently gathered in tools/generate-pages-full.py:
euro_items = [
    item for item in gallery
    if item['id'].startswith('EU') or item['id'].startswith('UK') or item['id'] in ['AU-40', 'AU-41']
]
print("euro_items count:", len(euro_items))
for idx, it in enumerate(euro_items):
    print(f"{idx+1}. ID={it['id']} block={it.get('block')} name={it.get('title',{}).get('zh', '')[:30]} img={it.get('image')}")
