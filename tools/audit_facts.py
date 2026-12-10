import json

with open('content/catalog/facts.json', 'r', encoding='utf-8') as fp:
    facts = json.load(fp)

# Changes to audit:
# fact-mpl-handle-lift-prerequisite: Tier A -> Tier B (physical constraint / industry observation, needs standard text verification)
# fact-compliance-panic-egress-en179: Tier A -> Tier B (needs official full text comparison)
# fact-torque-en12209-key-max: Tier A -> Tier B (needs official standard body comparison: EN 12209 vs EN 1303 torque limit clause)
# fact-compliance-red-cybersecurity: Tier A -> Tier B (delegated act summary, needs text comparison)
# fact-compliance-eu-cra-class1: Tier A -> Tier B (regulation summary, needs text comparison)
# fact-compliance-battery-removability: Tier A -> Tier B (regulation summary, needs text comparison)
# fact-compliance-battery-un383-iec: Tier A -> Tier B (testing manual summary, needs text comparison)
# fact-cylinder-nordic-oval: Tier A -> Tier B (Sold Secure SS312 / ASSA summary, needs full standard text)
# fact-door-gap-clearance: Tier A -> Tier B (DIN standard summary)

audit_log = []

for f in facts:
    fid = f['fact_id']
    old_tier = f['tier']
    new_tier = old_tier
    reason = "Maintained"

    if fid in [
        'fact-mpl-handle-lift-prerequisite',
        'fact-compliance-panic-egress-en179',
        'fact-torque-en12209-key-max',
        'fact-compliance-red-cybersecurity',
        'fact-compliance-eu-cra-class1',
        'fact-compliance-battery-removability',
        'fact-compliance-battery-un383-iec',
        'fact-cylinder-nordic-oval',
        'fact-door-gap-clearance'
    ]:
        new_tier = 'B'
        reason = "由二手摘要/法规条例摘要转录，未直接查阅标准完整印刷正文，降为 Tier B 并标记需对照正文"
        f['tier'] = new_tier
        if 'condition' in f:
            if isinstance(f['condition'], dict):
                f['condition']['zh'] = f['condition']['zh'] + "（需对照标准/法规正文）"
                f['condition']['en'] = f['condition']['en'] + " (requires full-text standard verification)"
    elif fid == 'fact-cylinder-euro-profile':
        # DIN 18252 17x33mm is verified against DIN 18252 geometry
        reason = "符合一手 DIN 18252 标准水滴型尺寸定义，维持 Tier A"

    audit_log.append({
        'fact_id': fid,
        'old_tier': old_tier,
        'new_tier': new_tier,
        'reason': reason
    })

with open('content/catalog/facts.json', 'w', encoding='utf-8') as fp:
    json.dump(facts, fp, indent=2, ensure_ascii=False)

print("Facts audited successfully. Summary of changes:")
for entry in audit_log:
    if entry['old_tier'] != entry['new_tier']:
        print(f"  {entry['fact_id']}: {entry['old_tier']} -> {entry['new_tier']} ({entry['reason']})")

