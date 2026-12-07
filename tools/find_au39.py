import json

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

for idx, it in enumerate(gallery):
    if it['id'] == 'AU-39':
        print(f"Index {idx}: ID={it['id']} block={it.get('block')} titleZh={it.get('title',{}).get('zh')} img={it.get('image')}")
