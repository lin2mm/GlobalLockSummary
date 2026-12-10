import json

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

for idx, it in enumerate(gallery):
    i = it['id']
    if i.startswith('AU-') or i.startswith('UK-') or i.startswith('EU-'):
        print(f"[{idx:02d}] {i:6s} block={it.get('block'):8s} img={it.get('image'):40s} titleZh={it.get('title',{}).get('zh','')[:30]}")
