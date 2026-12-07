import json, csv

with open('content/catalog/facts.json', 'r', encoding='utf-8') as fp:
    items = json.load(fp)

fieldnames = ['fact_id', 'topic', 'name_zh', 'name_en', 'value', 'unit', 'tier', 'source_id', 'page_path', 'anchor']

with open('content/data/facts.csv', 'w', newline='', encoding='utf-8') as fp:
    writer = csv.DictWriter(fp, fieldnames=fieldnames)
    writer.writeheader()
    for it in items:
        writer.writerow({
            'fact_id': it.get('fact_id', ''),
            'topic': it.get('topic', ''),
            'name_zh': (it.get('name') or {}).get('zh', ''),
            'name_en': (it.get('name') or {}).get('en', ''),
            'value': it.get('value', ''),
            'unit': it.get('unit', ''),
            'tier': it.get('tier', ''),
            'source_id': it.get('source_id', ''),
            'page_path': it.get('page_path', ''),
            'anchor': it.get('anchor', '')
        })

print("Generated content/data/facts.csv successfully with", len(items), "items")
