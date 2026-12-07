import os, re

files_to_audit = [
    'content/pages/zh/state-sensing.md',
    'content/pages/en/state-sensing.md',
    'content/pages/zh/frame-module.md',
    'content/pages/en/frame-module.md',
    'content/pages/zh/drive-protection.md',
    'content/pages/en/drive-protection.md',
    'content/pages/zh/adjacent-products.md',
    'content/pages/en/adjacent-products.md',
    'content/pages/zh/torque-current-estimate.md',
    'content/pages/en/torque-current-estimate.md',
    'content/pages/zh/design-guide.md',
    'content/pages/en/design-guide.md'
]

# Words to replace with neutral engineering expressions
replacements_zh = [
    ('铁律', '设计准则'),
    ('绝不能', '工程上不建议'),
    ('必须同时满足', '建议同时满足'),
    ('绝对物理优先', '最高响应优先'),
    ('严禁', '应严格避免'),
    ('100%', '完全'),
    ('死穴', '工程关注点')
]

replacements_en = [
    ('ironclad rule', 'design guideline'),
    ('Ironclad Rule', 'Design Guideline'),
    ('cannot copy it', 'cannot directly adopt it'),
    ('cannot be copied', 'cannot be directly adopted'),
    ('Must be satisfied simultaneously', 'Recommended to be satisfied concurrently'),
    ('strictly forbidden', 'strongly discouraged'),
    ('100%', 'fully')
]

for p in files_to_audit:
    with open(p, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if '/zh/' in p:
        for old, new in replacements_zh:
            c = c.replace(old, new)
    else:
        for old, new in replacements_en:
            c = c.replace(old, new)
    with open(p, 'w', encoding='utf-8') as fp:
        fp.write(c)
    print(f"Audited neutral wording in {p}")

