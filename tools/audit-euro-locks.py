import json, os, glob

with open('content/catalog/gallery.json') as f:
    gallery = json.load(f)

print(f"Total locks in gallery.json: {len(gallery)}")

# Euro locks: regionCode in ['europe5', 'eu'] or region contains Europe/UK/DIN/ABNT etc.
euro_locks = []
for item in gallery:
    rc = item.get('regionCode', '').lower()
    reg = item.get('region', '').lower()
    fid = item.get('familyId', '').lower()
    iid = item.get('id', '')
    if rc in ['europe5', 'eu'] or 'euro' in fid or 'multipoint' in fid or 'uk-5-lever' in fid or 'uk-oval' in fid:
        euro_locks.append(item)

print(f"Identified European / UK / Euro-standard items: {len(euro_locks)}")
for lk in euro_locks:
    img = lk.get('image', '')
    img_exists = os.path.exists(img.lstrip('/')) if img else False
    schematic = lk.get('installationGuide', {}).get('schematic', '')
    schematic_exists = os.path.exists(schematic.lstrip('/')) if schematic else False
    title = lk.get('title', {}).get('zh', '')
    print(f"ID: {lk['id']} | Region: {lk.get('regionCode')} | Family: {lk.get('familyId')} | Img: {img} (Exists: {img_exists}) | Svg: {schematic} (Exists: {schematic_exists}) | Title: {title[:25]}")

