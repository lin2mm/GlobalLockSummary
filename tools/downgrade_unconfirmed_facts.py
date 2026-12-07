import json

with open('content/catalog/facts.json', 'r', encoding='utf-8') as fp:
    facts = json.load(fp)

# Downgrade facts that lack primary standard full-text to Tier C (Secondary reference)
downgrade_ids = {
    'fact-torque-en12209-key-max': 'C',
    'fact-mpl-handle-lift-prerequisite': 'C',
    'fact-compliance-panic-egress-en179': 'C',
    'fact-deadbolt-thickness-euro': 'C',
    'fact-door-gap-clearance': 'C',
    'fact-backset-euro-standard': 'C'
}

for f in facts:
    fid = f['fact_id']
    if fid in downgrade_ids:
        old_tier = f.get('tier')
        f['tier'] = downgrade_ids[fid]
        print(f"Fact {fid}: {old_tier} -> {f['tier']}")

with open('content/catalog/facts.json', 'w', encoding='utf-8') as fp:
    json.dump(facts, fp, indent=2, ensure_ascii=False)

print("facts.json updated with conservative Tier C downgrades!")
