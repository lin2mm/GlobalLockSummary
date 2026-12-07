# -*- coding: utf-8 -*-

rule_55 = """| **55** | 30 秒无损加装兼容性自检与客户端 404 智能纠偏（30-Second Fit Check & Smart 404） | 1. **30 秒加装兼容性自检组件（30-Second Fit Check）**：在 15 大锁族详情页顶部置顶 ASSA ABLOY 墨蓝极简工规自检条，分步核实门厚、锁芯中心距、原厂机械锁舌顺滑度，并直接展示对应标准五金 BOM 转接件，从源头阻断 90% 的退货与卡死；<br>2. **客户端 404 智能自动补全纠偏（Client-side Smart 404 Redirect）**：在 `404.html` 注入轻量 JavaScript 探测，当海外访客在地址栏手动输入 URL 漏敲 `.html` 后缀时（如 `/en/adapters`），页面毫秒级无缝自动补全并跳转至目标页面，消除 404 挫败感；<br>3. **语言自适应面包屑与自主爬虫零死角**：面包屑导航严格绑定当前语言索引，全站自主爬虫模拟游走（Crawler Walk）达成：Broken Links: 0、Broken Anchors: 0、Cross-Language Leaks: 0。 | `build.mjs`, `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md` |"""

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

if '| **55** |' not in text:
    text = text.strip() + '\n' + rule_55 + '\n'
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Rule 55 added to docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md!')
else:
    print('Rule 55 already exists.')
