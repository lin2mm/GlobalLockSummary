import json, csv

with open('content/catalog/standards.json', 'r', encoding='utf-8') as fp:
    data = json.load(fp)

items = data.get('standards', [])
fieldnames = ['id', 'name_zh', 'name_en', 'region', 'scope_zh', 'scope_en', 'mandatory', 'status']

with open('content/data/standards.csv', 'w', newline='', encoding='utf-8') as fp:
    writer = csv.DictWriter(fp, fieldnames=fieldnames)
    writer.writeheader()
    for it in items:
        writer.writerow({
            'id': it.get('id', ''),
            'name_zh': (it.get('name') or {}).get('zh', ''),
            'name_en': (it.get('name') or {}).get('en', ''),
            'region': it.get('region', ''),
            'scope_zh': (it.get('scope') or {}).get('zh', ''),
            'scope_en': (it.get('scope') or {}).get('en', ''),
            'mandatory': it.get('mandatory', False),
            'status': it.get('status', 'verified')
        })

print("Generated content/data/standards.csv successfully with", len(items), "items")
