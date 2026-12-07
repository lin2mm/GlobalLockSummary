# -*- coding: utf-8 -*-

rule_59 = """| **59** | 跨会话/跨模型 Master 索引与 Notion 知识库双向同步协议（Cross-Session Notion Sync） | 1. **Notion 跨会话中央索引双向注册**：在 Notion `AI 会话登记 · Session Registry` 中建立 GlobalLockSummary 专属会话卡片与完整子页面，沉淀项目元数据、资产规模、目录拓扑与跨模型（Claude/ChatGPT/Perplexity/Arena）极速接入 4 步法；<br>2. **仓库本地跨会话总索引（`docs/00_SESSION_AND_WORKSPACE_MASTER_INDEX.md`）**：建立与 Notion 100% 对齐的 Master 索引树，全面记录 8 大板块、74 款锁型、41 篇工况、12 款 BOM、8 大自动化测试套件与自主爬虫规范；<br>3. **测试与爬虫持续全绿**：全站 232 页面拓扑 100% 通过 8 大测试与自主爬虫断言，远端同步维持 Clean。 | `docs/00_SESSION_AND_WORKSPACE_MASTER_INDEX.md`, Notion Page `42c5e938-8685-8114-a49c-f8d51b284005`, `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md` |"""

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

if '| **59** |' not in text:
    text = text.strip() + '\n' + rule_59 + '\n'
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Rule 59 added to docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md!')
else:
    print('Rule 59 already exists.')
