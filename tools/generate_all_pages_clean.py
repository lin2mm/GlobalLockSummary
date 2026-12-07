import json, re, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

with open(os.path.join(ROOT, 'content/catalog/gallery.json'), 'r', encoding='utf-8') as f:
    gallery = json.load(f)

# The 22 European related items:
# EU-19, EU-20, EU-21, EU-22, EU-23, EU-27, EU-28, EU-24, EU-25, EU-26 (10)
# EU-29, EU-30, EU-31, EU-32, AU-19, UK-01 (6)
# EU-35, EU-36, EU-37, EU-38, UK-03, UK-04 (6)
# Total: 22 items!
eu_catalog_items = [
    it for it in gallery
    if it['id'].startswith('EU-') or it['id'].startswith('UK-') or it['id'] == 'AU-19'
]

print(f"Total eu_catalog_items: {len(eu_catalog_items)}")
for idx, it in enumerate(eu_catalog_items):
    print(f"[{idx+1:02d}] {it['id']:6s} block={it.get('block'):8s} img={it.get('image')} title={it.get('title',{}).get('zh','')[:28]}")

