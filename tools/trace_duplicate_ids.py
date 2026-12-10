import json

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

ids = {}
for i, it in enumerate(gallery):
    ids.setdefault(it['id'], []).append(i)

for k, v in ids.items():
    if len(v) > 1:
        print(f"Duplicate {k}: indices {v}")
