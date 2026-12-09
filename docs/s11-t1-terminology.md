# docs/s11-t1-terminology.md: 术语统一复核清单 (S11-T1: 竞品 → 后装锁)

本文档记录 S11-T1 阶段将面向用户的可见文本由“竞品”统一调整为“后装锁”的执行情况、替换记录与需要细节轮复核的文案条目。

---

## 一、替换原则与保护范围

1. **可见文字替换**：全站页面标题（title）、元数据（meta description）、导航标签、表头、按钮及正文可见文字中的“竞品”统一调整为“后装锁”；七步流程第 0 步统一调整为“0 看后装锁”。
2. **禁止修改项（技术安全保护）**：
   - URL 路径：保留 `/zh/competitors.html`、`/en/competitors.html`、`/competitors/` 及别名路由。
   - 文件名与目录名：保留 `competitors.md`、`competitors-*.md` 及 `assets/competitors/`。
   - CSS 类名与 HTML 属性：保留 `competitor-spotlight-*`、`data-competitor`、锚点 ID 等。
   - JSON 键名与数据字典：保留 JSON 中的 key 键名（如 `competitors` 字段名）。

---

## 二、替换后语境与细节复核建议表

对统一替换后可能存在语感偏转或需要细节轮斟酌的条目进行单独登记：

| 文件 | 行号 | 原文 | 改后 | 是否建议细节轮复核 | 语境说明与建议 |
| :--- | :---: | :--- | :--- | :---: | :--- |
| `content/catalog/pages.json` | 213, 261 等 | August Wi-Fi Smart Lock 竞品工程解析 | August Wi-Fi Smart Lock 后装锁工程解析 | 建议复核 | 可在后续文案精修时微调为“后装智能锁工程解析”更显通顺。 |
| `content/catalog/retrofit-index.json` | 21 | 竞品调研与代际取舍 (Nuki/Tedee/Danalock/Yale) | 后装锁调研与代际取舍 (Nuki/Tedee/Danalock/Yale) | 无需复核 | 语意准确，表达针对后装锁方案的调研与取舍。 |
| `content/catalog/sources.json` | 425 | 且所测竞品均为厂商自行采购的局部样本 | 且所测后装锁均为厂商自行采购的局部样本 | 无需复核 | 语意自然通顺，中立客观测评。 |
| `content/pages/zh/competitors.md` | 2 | title: "主流后装智能锁竞品工程对比总览" | title: "主流后装智能锁工程对比总览" | 无需复核 | 消除“竞品”冗余词，表意更加精炼专业。 |
| `content/pages/zh/competitors.md` | 25 | Hardware Teardown &middot; 竞品方案横评 | Hardware Teardown &middot; 后装锁方案横评 | 无需复核 | 表达对各类后装智能锁方案的横向评测。 |
| `content/pages/zh/competitors.md` | 288 | ## 全部竞品工程清单 | ## 全部后装锁工程清单 | 无需复核 | 列表标题，中立客观。 |
| `content/pages/zh/competitors.md` | 291 | ## 12 款主流竞品实物图鉴与直达 | ## 12 款主流后装锁实物图鉴与直达 | 无需复核 | 规避攻击性用词，体现图鉴工具属性。 |
| `content/pages/zh/patent-avoidance.md` | 56, 87, 118, 145 | 竞品基准 (Nuki Plate A) | 后装锁基准 (Nuki Plate A) | 建议复核 | 后续细节轮可斟酌是否表述为“行业标杆锁具基准”或保持“后装锁基准”。 |
| `content/pages/zh/torque-current-estimate.md` | 183 | 表 B：12 款主流竞品标称扭矩与驱动条件 | 表 B：12 款主流后装锁标称扭矩与驱动条件 | 无需复核 | 严谨表达后装产品电机的标称力矩指标。 |
| `content/pages/zh/torque-current-estimate.md` | 204 | 匹配比值 = 竞品标称工作扭矩 ÷ 锁族需求上限阻力 | 匹配比值 = 后装锁标称工作扭矩 ÷ 锁族需求上限阻力 | 无需复核 | 公式定义清晰准确。 |
| `content/pages/zh/torque-current-estimate.md` | 210 | 后装锁为二手参考 | 后装锁为二手参考 | 建议复核 | 可在后续微调为“数据来源为第三方二手参考”。 |
| `content/site.json` | 68 | "label": "竞品对比" | "label": "后装锁对比" | 无需复核 | 导航栏可见文本已统一更新为中立的“后装锁对比”。 |
| `content/site.json` | 178 | "0. 看竞品 (8 大标杆品牌代际演进)" | "0. 看后装锁 (8 大标杆品牌代际演进)" | 无需复核 | 七步工程流程第 0 步全局可见名称已彻底对齐。 |

---

## 三、保留“竞品”的位置及原因说明

除上述已完成替换的可见文字外，全站仍有少量位置保留了“竞品”字样，其保留原因如下：
1. **历史文档与归档记录**：
   - `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md`、`docs/S9a_HOMEPAGE_UX_AND_IA_PROPOSAL.md` 等历史版本架构讨论与立项文档，保留作为过程历史事实记录，不改动历史档案。
2. **S10 原型归档目录**：
   - `public/s10-layout/` 与 `docs/s10-layout/` 下的原型文件属于 S10 阶段冻结的历史产物（待 S11-R4 统一审计与清理），本次不干扰该目录以保证溯源。
3. **构建脚本内部逻辑**：
   - `tools/generate_pages_json.mjs` 中的内部 category 映射逻辑（如 `if (rel.includes('competitors'))`），不面向最终用户展示。
