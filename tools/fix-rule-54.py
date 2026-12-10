# -*- coding: utf-8 -*-

rule_54_clean = """| **54** | 全网去 GitHub 暴露与纯净 Cloudflare 独立域铁律（Zero-GitHub Whitelabel Domain） | 1. **彻底清除全网可见 GitHub 外链**：全站 229 页移除页脚“Source on GitHub”及详情页“Edit on GitHub”链接，错误与资料提报统一切换至站内免翻墙直连反馈（`#feedback`）；<br>2. **全站 Base URL 与规范链接白标化**：`build.mjs` 中的 `BASE_URL` 默认设为 Cloudflare 官方发布域 `https://globallocksummary.pages.dev`，所有 OpenGraph、Canonical、Sitemap、JSON-LD 产物中 100% 杜绝 `lin2mm.github.io` 与 `github.com`；<br>3. **官方标准溯源合规**：锁族与标准中的外部资料来源替换为公认国家五金标准机构（Standards Australia, JISC, ASTM），既符合数据完整性校验，又保持对普通访客的完全公网独立性。 | `build.mjs`, `src/layout.mjs`, `content/site.json`, `content/pages/`, `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md` |"""

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

import re
text = re.sub(r'\|\s*\*\*54\*\*\s*\|[^\n]*\n', rule_54_clean + '\n', text)

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated rule 54 cleanly!")
