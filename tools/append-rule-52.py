# -*- coding: utf-8 -*-

rule_52 = """| **52** | 英文站点地道化与海外工程适配准则（EN Localization & Cross-Brand Parity） | 1. **全域语言纯度守护**：英文版页面（`content/pages/en/`）及其发布产物（`_site/en/`）严禁混杂中文字符（日本刻印与中文字符集专用词除外），转接件 BOM 卡片、避坑实录与底部直连反馈表单 100% 英文地道化；<br>2. **B2B 跨品牌互换矩阵（Cross-Brand Interchangeability）**：在畅销矩阵（`bestseller-matrix.md`）与选型页建立海外一线商用品牌（Schlage, Kwikset, ABUS, BKS, MIWA, GOAL, Lockwood, Yale）与标准化 Retrofit 方案的快速匹配索引；<br>3. **英制/公制双重尺寸并列（Dual Imperial & Metric）**：针对北美及英联邦国家受众习惯，关键安装与打孔参数一律采用双制显示（如 54mm (2-1/8"), 60mm (2-3/8") / 70mm (2-3/4")）；<br>4. **合规与无损加装核心定位**：强化海外租客与商业场景关切的 100% Reversible、No-Drill、Fire Egress (EN 179/UL 10C) 与应急离合器双向保留标准。 | `content/pages/en/adapters.md`, `content/pages/en/bestseller-matrix.md`, `content/pages/en/drilling-templates.md`, `src/layout.mjs`, `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md` |"""

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

if '| **52** |' not in text:
    text = text.strip() + '\n' + rule_52 + '\n'
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Rule 52 added to docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md!')
else:
    print('Rule 52 already exists.')
