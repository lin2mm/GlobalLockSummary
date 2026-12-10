import glob

# 100% in CSS styles like width: 100% is fine, but in text we should replace:
# "绝不" -> "不"
# "铁律" -> "准则"
# "严禁" -> "禁止" 或 "切忌"
# "100% Keyless" -> "全无钥匙"
# "100% 适配率" -> "高适配率"

files = glob.glob('content/**/*.md', recursive=True)

for p in files:
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()

    orig = c
    c = c.replace('绝不复制', '不复制')
    c = c.replace('绝不可只靠', '不可只靠')
    c = c.replace('绝不可仅仅依赖', '不宜仅仅依赖')
    c = c.replace('无泄密铁律', '无泄密安全准则')
    c = c.replace('估算”铁律', '估算”准则')
    c = c.replace('严禁直接用于', '切忌直接用于')
    c = c.replace('绝对严禁凭主观臆想', '不得凭主观臆想')
    c = c.replace('严禁后装加装', '切忌后装加装')
    c = c.replace('严禁使用死夹', '禁止使用死夹')
    c = c.replace('耐火构件严禁在门扇上违规开孔', '耐火构件禁止在门扇上违规开孔')
    c = c.replace('极高（100% 适配率）', '极高（标称高适配率）')
    c = c.replace('100% (Due to flat tailpiece)', 'High compatibility (flat tailpiece)')
    c = c.replace('100% (Standard Euro cylinder)', 'High compatibility (Euro cylinder)')
    c = c.replace('100% Keyless', 'Keyless')
    c = c.replace('100% 无物理钥匙', '纯无物理钥匙')

    if c != orig:
        with open(p, 'w', encoding='utf-8') as f:
            f.write(c)
        print(f"Sanitized terms in {p}")

print("Cleaned all exaggerated expressions!")
