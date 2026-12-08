# -*- coding: utf-8 -*-

rule_61 = """| **61** | 第五轮工程研发与数据真实性严密准则 (K11 Rigor Rules) | 1. **全仓检索铁律**：声明“缺失/没有记录”之前，必须全仓搜索并列出搜过的文件路径与具体命令；<br>2. **统一来源登记准则**：来源登记以全仓综合记录为准（`gallery.json`, `image_sources.json`, `photo_manifest.csv`, `provenance_map.json`），严禁只查阅单一文件；<br>3. **多通道联网判别规范**：不得仅因单个工具（如 curl）失败就轻率断言“不能联网”，必须逐一测试平台代理、连接器、node fetch、curl 与包管理器通道；<br>4. **配色审查与量化计算准则**：修改配色之前必须先执行全站颜色盘点；报告中的一切对比度数值必须由 Python/Node 脚本实际计算并输出终端原文，严禁口算或估计；<br>5. **物理真实性第一**：自绘或示意图必须带有“示意·待核”水印且严禁冒充申报或实物图；无物理实测来源的参数统一标注“工程假设”或“未获取”。 | `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md`, `docs/IMAGE_ACQUISITION_METHOD.md`, `docs/COLOR_AUDIT.md` |"""

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

if '| **61** |' not in text:
    text = text.strip() + '\n' + rule_61 + '\n'
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Rule 61 added to docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md!')
else:
    print('Rule 61 already exists.')
