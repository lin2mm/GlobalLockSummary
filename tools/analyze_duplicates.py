import json

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

# check each block count
blocks = {}
for it in gallery:
    b = it.get('block', 'unknown')
    blocks[b] = blocks.get(b, 0) + 1
print("Block counts:", blocks)

# check duplicate IDs across the entire file
ids = {}
for idx, it in enumerate(gallery):
    i = it['id']
    if i in ids:
        ids[i].append(idx)
    else:
        ids[i] = [idx]

for i, indices in ids.items():
    if len(indices) > 1:
        print(f"Duplicate ID {i} at indices {indices}")
        for idx in indices:
            print(f"  [{idx}] block={gallery[idx].get('block')} title={gallery[idx].get('title',{}).get('zh')[:30]} img={gallery[idx].get('image')}")
