import json

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

for idx, it in enumerate(gallery):
    if it['id'].startswith('AU-'):
        print(f"[{idx}] ID={it['id']} block={it.get('block')} title={it.get('title',{}).get('zh')} img={it.get('image')}")
