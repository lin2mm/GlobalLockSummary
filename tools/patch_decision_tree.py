import json

with open('content/catalog/decision-tree.json', 'r', encoding='utf-8') as f:
    tree = json.load(f)

# 1. In question "region", add nordic-oval-cylinder to "eu" or a new option?
# In question "region", option "eu" (Continental Europe):
for opt in tree['questions'][0]['options']:
    if opt['id'] == 'eu':
        opt['add']['nordic-oval-cylinder'] = 2
        opt['add']['swiss-round-cylinder'] = 2

# 2. In question "keyhole", option "euro-cyl" or "oval-cyl":
for opt in tree['questions'][2]['options']:
    if opt['id'] == 'oval-cyl':
        opt['add']['nordic-oval-cylinder'] = 5
    elif opt['id'] == 'euro-cyl':
        opt['add']['swiss-round-cylinder'] = 4

with open('content/catalog/decision-tree.json', 'w', encoding='utf-8') as f:
    json.dump(tree, f, indent=2, ensure_ascii=False)

print("Updated decision-tree.json")
