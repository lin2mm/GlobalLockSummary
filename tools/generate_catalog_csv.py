import json, csv

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as fp:
    items = json.load(fp)

fieldnames = ['id', 'candidateId', 'familyId', 'title_zh', 'title_en', 'region', 'regionCode', 'status', 'tierClass', 'sourceUrl']

def extract_region(reg):
    if isinstance(reg, dict):
        return reg.get('en') or reg.get('zh') or ''
    return str(reg) if reg is not None else ''

def extract_title(t, lang):
    if isinstance(t, dict):
        return t.get(lang, '')
    return str(t) if t is not None else ''

# Write to both content/data/catalog.csv and _site/data/catalog.csv
for out_path in ['content/data/catalog.csv', '_site/data/catalog.csv']:
    with open(out_path, 'w', newline='', encoding='utf-8') as fp:
        writer = csv.DictWriter(fp, fieldnames=fieldnames)
        writer.writeheader()
        for it in items:
            writer.writerow({
                'id': it.get('id', ''),
                'candidateId': it.get('candidateId', ''),
                'familyId': it.get('familyId', ''),
                'title_zh': extract_title(it.get('title'), 'zh'),
                'title_en': extract_title(it.get('title'), 'en'),
                'region': extract_region(it.get('region')),
                'regionCode': it.get('regionCode', ''),
                'status': it.get('status', ''),
                'tierClass': it.get('tierClass', ''),
                'sourceUrl': it.get('sourceUrl', '')
            })

print("Generated catalog.csv successfully with", len(items), "items")
