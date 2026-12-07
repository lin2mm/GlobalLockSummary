import json

# 1. Update standards.json
with open('content/catalog/standards.json', 'r', encoding='utf-8') as fp:
    stds_data = json.load(fp)

for s in stds_data.get('standards', []):
    if s['id'] == 'au-as4174':
        s['id'] = 'as-4145-2'
        s['code'] = 'AS 4145.2-2008'
        s['status'] = 'verified'
        s['title'] = {
            'en': 'Locksets and hardware for doors and windows - Mechanical locksets',
            'zh': '门窗锁具及五金 - 机械锁具（澳洲标准）'
        }
        s['scope'] = {
            'en': 'Australian Standard AS 4145.2 specifies general design requirements and testing for mechanical locksets and latches on doors and windows, establishing security and durability grading.',
            'zh': '澳洲国家标准 AS 4145.2 规定了门窗用机械锁具与门闩的通用设计要求、物理防破坏等级、回弹力矩与耐久性试验方法。'
        }
        s['decides'] = {
            'en': ['Physical dimensions and security grading (Levels D1-D10, S1-S10) for Australian deadlatches and mortice locks'],
            'zh': ['规范了澳洲外装夜闩与插芯锁具的机械尺寸公差与安全等级（D1-D10 耐久、S1-S10 安全）']
        }
        s['whyItMattersForRetrofit'] = {
            'en': 'Australia has unique rim deadlatch geometries (such as Lockwood 001) that follow AS 4145 specifications.',
            'zh': '澳洲拥有独特的 Lockwood 001 式外装夜闩几何，必须遵循 AS 4145.2 标准定义配合公差。'
        }
        s['sources'] = [{
            'title': 'Standards Australia: AS 4145.2-2008 Locksets and hardware for doors and windows',
            'url': 'https://store.standards.org.au/product/as-4145-2-2008'
        }]

with open('content/catalog/standards.json', 'w', encoding='utf-8') as fp:
    json.dump(stds_data, fp, indent=2, ensure_ascii=False)
print("Updated content/catalog/standards.json: replaced au-as4174 with as-4145-2")

# 2. Update lock-families
for fam_path in ['content/catalog/lock-families/au-deadlatch.json', 'content/catalog/lock-families/padlock-hasppad.json']:
    with open(fam_path, 'r', encoding='utf-8') as fp:
        fam_data = json.load(fp)
    fam_data['standards'] = ['as-4145-2' if x == 'au-as4174' else x for x in fam_data.get('standards', [])]
    with open(fam_path, 'w', encoding='utf-8') as fp:
        json.dump(fam_data, fp, indent=2, ensure_ascii=False)
    print(f"Updated {fam_path}")

# 3. Add as-4145-2 source to content/catalog/sources.json
with open('content/catalog/sources.json', 'r', encoding='utf-8') as fp:
    sources = json.load(fp)

if not any(x['id'] == 'src-as-4145-2' for x in sources):
    sources.append({
        'id': 'src-as-4145-2',
        'title': {
            'zh': 'AS 4145.2-2008: 门窗用锁具与五金 - 机械锁具',
            'en': 'AS 4145.2-2008: Locksets and hardware for doors and windows - Mechanical locksets'
        },
        'publisher': 'Standards Australia',
        'date': '2008-12',
        'tier': 'A',
        'summary': {
            'zh': '澳洲门窗机械锁具的核心权威标准，规定了锁具安全等级（S1-S10）、耐久等级（D1-D10）、外装夜闩（Rim Deadlatch）与插芯锁体的关键物理性能。',
            'en': 'Authoritative Australian national standard defining physical security (S1-S10) and durability (D1-D10) test protocols for mechanical locksets and rim deadlatches.'
        },
        'external_url': 'https://store.standards.org.au/product/as-4145-2-2008'
    })
    with open('content/catalog/sources.json', 'w', encoding='utf-8') as fp:
        json.dump(sources, fp, indent=2, ensure_ascii=False)
    print("Added src-as-4145-2 to content/catalog/sources.json")

