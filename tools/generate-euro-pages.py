import json, os

gallery = json.load(open('content/catalog/gallery.json'))

# Filter Euro / UK / Euro-standard items
euro_items = [
    item for item in gallery
    if item['id'].startswith('EU') or item['id'].startswith('UK') or item['id'] in ['AU-40', 'AU-41']
]

print(f"Euro catalog items: {len(euro_items)}")
