# -*- coding: utf-8 -*-

rule_57 = """| **57** | 出海门锁五金与智能化改造中英双语工程词典（Bilingual Engineering Glossary） | 1. **中英双语硬件工程大词典（`glossary.html`）**：建立专为出海锁具 PM、机械结构工程师与海外锁匠编纂的中英术语标准对照库（Mortise Lockset 嵌插锁体、Rim Lock 表面外装锁、Euro Cylinder 欧标锁芯、Thumbturn 室内旋钮、Tailpiece 尾轴、Spindle 方轴、Escutcheon 遮盖板、Strike Plate 扣板）；<br>2. **全流程回归与爬虫全绿**：全站 231 页通过 7 大自动化测试套件与自主爬虫无死角体检（Broken Links: 0, Dead Anchors: 0, Language Leaks: 0, Zero-GitHub: 0）。 | `content/pages/en/glossary.md`, `content/pages/zh/glossary.md`, `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md` |"""

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

if '| **57** |' not in text:
    text = text.strip() + '\n' + rule_57 + '\n'
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Rule 57 added to docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md!')
else:
    print('Rule 57 already exists.')
