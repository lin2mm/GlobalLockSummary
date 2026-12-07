# -*- coding: utf-8 -*-

rule_56 = """| **56** | 门框倒角工规、电机阻力扭矩图谱与锁匠行话词典（Torque Profiles & Jargon Cheat Sheet） | 1. **门框扣板 2mm 倒角工规规程（Strike Plate C2 Chamfering Spec）**：在避坑实录（`field-issues.md`）详细图解消除 65% 电机堵转的黄金工法：扣板死角倒角 R2.0mm、顶部门框换装 76mm (3-inch) 淬火木螺丝、底盒深凿 ≥25.4mm；<br>2. **典型旋转操作扭矩图谱（Typical Operating Torque Profiles）**：在 15 大机械锁族中注入电机工程扭矩标准（ANSI 死锁 0.18~0.35 N·m，欧标 0.22~0.45 N·m，多点抬把手 2.5~4.2 N·m，日规精密 0.15~0.30 N·m），为电机减速箱与电池选型提供硬量化基准；<br>3. **出海锁匠常用缩略语速查表（Locksmith Jargon Cheat Sheet）**：在工业索引（`indigenous-guides.md`）全量上线 KA、KD、MK、BS、PZ、US26D、US19 等海外采购与工程对接行话字典。 | `content/pages/zh/field-issues.md`, `content/pages/en/field-issues.md`, `content/pages/zh/indigenous-guides.md`, `content/pages/en/indigenous-guides.md`, `build.mjs`, `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md` |"""

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

if '| **56** |' not in text:
    text = text.strip() + '\n' + rule_56 + '\n'
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Rule 56 added to docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md!')
else:
    print('Rule 56 already exists.')
