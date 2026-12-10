import re

files_to_clean = [
    'content/pages/zh/multipoint-locks.md',
    'content/pages/en/multipoint-locks.md',
    'content/pages/zh/torque-current-estimate.md',
    'content/pages/en/torque-current-estimate.md',
    'content/pages/zh/drive-protection.md',
    'content/pages/en/drive-protection.md',
    'content/pages/zh/state-sensing.md',
    'content/pages/en/state-sensing.md',
    'content/pages/zh/frame-module.md',
    'content/pages/en/frame-module.md'
]

for p in files_to_clean:
    with open(p, 'r', encoding='utf-8') as fp:
        c = fp.read()

    # In visible text, replace `fact-current-calc-...` with clean descriptive tags
    c = re.sub(r'<code>fact-current-calc-[a-z-]+</code>', '<span style="font-size:0.75rem; color:#64748b; font-weight:600;">工程计算模型</span>', c)
    c = re.sub(r'<code>fact-[a-z0-9-]+</code>', '<span style="font-size:0.75rem; color:#64748b; font-weight:600;">参数基准</span>', c)

    # In visible text, replace `src-current-estimate-formula` link text with human-readable title
    c = c.replace('>src-current-estimate-formula ↗<', '>电机动力学计算模型 ↗<')
    c = c.replace('>src-current-estimate-formula &#8599;<', '>Motor Powertrain Formula &#8599;<')
    c = c.replace('>src-ti-drv8213 ↗<', '>TI DRV8213 数据手册 ↗<')
    c = c.replace('>src-ti-drv8213 &#8599;<', '>TI DRV8213 Datasheet &#8599;<')
    c = c.replace('>src-en-12209 (EN 12209 机械锁具标准)<', '>EN 12209 机械锁具标准 (需对照正文)<')
    c = c.replace('>src-en-12209 (EN 12209 Building Hardware Standard)<', '>EN 12209 Mechanical Locks (Standard Check Required)<')
    c = c.replace('>src-field-measurement (现场实测待核规范)<', '>现场实测规范 (待核实测)<')
    c = c.replace('>src-field-measurement (Field Measurement Protocol)<', '>Field Measurement Protocol (Pending)<')

    # Replace "事实卡编号与可信度" table header with "参数性质与可信度"
    c = c.replace('事实卡编号与可信度', '参数性质与可信度')
    c = c.replace('Fact Card ID &amp; Confidence', 'Classification &amp; Confidence')

    # Replace "Tier D 级" visible text with "工程假设"
    c = c.replace('Tier D 级（工程假设/理论推算）', '工程假设（理论推算）')
    c = c.replace('Tier D 级（工程假设）', '工程假设')
    c = c.replace('Tier D 级', '工程假设')
    c = c.replace('Confidence D (Engineering Hypothesis)', 'Engineering Hypothesis')
    c = c.replace('Tier D (Engineering Hypothesis)', 'Engineering Hypothesis')

    # Replace "事实卡区块" in H2 with "工程参数区块"
    c = c.replace('(事实卡区块)', '(工程参数区块)')

    with open(p, 'w', encoding='utf-8') as fp:
        fp.write(c)
    print(f"Cleaned visible internal IDs in {p}")

