import json

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

for idx, it in enumerate(gallery):
    if it['id'] in ['AU-39', 'AU-40', 'AU-41', 'UK-42']:
        print(f"[{idx}] {it['id']} block={it.get('block')} title={it.get('title',{}).get('zh')}")
