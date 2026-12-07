import json

with open('content/catalog/facts.json', 'r', encoding='utf-8') as fp:
    facts = json.load(fp)

for f in facts:
    if f['fact_id'] == 'fact-torque-en12209-key-max':
        f['name'] = {
            'zh': '锁芯钥匙操作最大力矩 (EN 1303 分级表 / 需对照 EN 12209 正文)',
            'en': 'Key Operating Torque Benchmark (EN 1303 classification / Needs EN 12209 text check)'
        }
        f['condition'] = {
            'zh': 'EN 1303 锁芯扭矩测试要求为 ≤ 1.5 N·m；EN 12209 锁体整机操作扭矩待对照正文复核',
            'en': 'EN 1303 cylinder test specifies ≤ 1.5 N·m; EN 12209 full mortise operating torque pending standard text verification'
        }
        f['tier'] = 'B'
        f['source_id'] = 'src-en-1303'

with open('content/catalog/facts.json', 'w', encoding='utf-8') as fp:
    json.dump(facts, fp, indent=2, ensure_ascii=False)

print("Updated fact-torque-en12209-key-max in facts.json!")
