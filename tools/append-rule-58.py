# -*- coding: utf-8 -*-

rule_58 = """| **58** | 英文站全站 CJK 中文字符深度清零与自动化防泄漏看门狗（Zero-CJK in English Pages） | 1. **全站英文页面 CJK 彻底清零（Zero-CJK in _site/en）**：针对英文首页卡片「基准: 」、日韩/欧陆锁型详情页「日式超薄锁体间隙」、Schema.org JSON-LD 结构化数据、三级施工工况参数（典型门厚、螺栓方轴、抬把手阻尼、离合锁芯白名单等），实施全量中英字段双语化，彻底阻断中文向英文站渗透；<br>2. **CI 自动化防泄漏测试套件（`tests/no-cjk-in-english.test.mjs`）**：将英文站 CJK 字符泄漏检测纳入 `npm test`（第 8 大测试），每次构建与 CI 自动化扫描 `_site/en` 每一个 HTML 文件的每一行，若发现非豁免中文立刻熔断构建；<br>3. **测试全绿与全自主爬虫**：Broken Links: 0、Dead Anchors: 0、Cross-Language Leaks: 0，8 大自动化测试套件 100% 绿灯。 | `build.mjs`, `package.json`, `tests/no-cjk-in-english.test.mjs`, `content/catalog/gallery.json`, `content/catalog/installation-cases.json`, `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md` |"""

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

if '| **58** |' not in text:
    text = text.strip() + '\n' + rule_58 + '\n'
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Rule 58 added to docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md!')
else:
    print('Rule 58 already exists.')
