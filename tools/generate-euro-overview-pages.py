import json, os

gallery = json.load(open('content/catalog/gallery.json'))

# Euro items in gallery
euro_catalog_items = [
    item for item in gallery
    if item['id'].startswith('EU') or item['id'].startswith('UK') or item['id'] in ['AU-40', 'AU-41']
]

print(f"Total catalog euro items: {len(euro_catalog_items)}")
for it in euro_catalog_items:
    print(it['id'], it.get('title', {}).get('zh'), it.get('image'))

