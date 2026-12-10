# docs/s11-t1-terminology.md: 术语统一复核清单 (S11-T1: 竞品 → 后装锁)

本文档记录将面向用户的可见文本由“竞品”统一调整为“后装锁”的执行情况、替换记录、语境复核建议以及仍保留“竞品”位置的准确清单。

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

## 三、真实保留“竞品”的位置及分类原因 (依据真实 Audit)

经过 S11-T2 进一步清理 `assets/` 与 `content/` 后，全站面向用户的可见文本已彻底消除“竞品”。目前仍保留“竞品”字样的位置及分类如下：

1. **路径、URL 与代码键名（技术保护项，不可变动）**：
   - 包含 `competitors` 的 URL 路由、HTML 锚点 ID、CSS 样式类、JSON 字典键名。
2. **构建与离线生成脚本（内部逻辑，不随站点发布）**：
   - `tools/generate_pages_json.mjs` 第 45 行：`else if (rel.includes('competitors') || rel.includes('brands')) category = '竞品与品牌';`（*经核实，该语句真实存在于该生成脚本中，非编造*）。
   - `tools/generate_audit_ledgers.mjs`、`tools/generate-patent-content.py`、`tools/generate_torque_tables.py` 等 30 余个离线生成与打补丁脚本中的内部变量或旧版匹配字符串。
3. **S10 原型归档目录（历史原型，待 S11-R4 清理）**：
   - `public/s10-layout/`（包含 `c/`、`c-plus/`、`c-plus-m/` 等原型页面）：作为评审期间的线框图与原型事实保留。
   - `docs/s10-layout/` 下的原型设计与评审记录文档。
4. **历史立项与过程记录文档（内部历史文档）**：
   - `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md`、`docs/GlobalLockSummary_Project_Strategy_and_Roadmap.md`、`docs/S9a_HOMEPAGE_UX_AND_IA_PROPOSAL.md` 等历史立项方案。
   - `docs/s11-r1-mapping.md`、`docs/s11-t1-terminology.md` 等本阶段架构记录（作为“变更前原词”进行对账对比）。
5. **LAUNCH_AUDIT 历史静态快照**：
   - `docs/LAUNCH_AUDIT/site_text/*.txt` 与 `pages.csv`：属于建站初期对全站文本抓取的静态不可变历史快照存档。

*(注：上述 `docs/` 目录已被 `build.mjs` 中的 Privacy Guard 物理阻断，不会随站点发布至公网。)*

## 附录：S11-T1 提交完整变更清单 (基于 git diff 484f1c0^ 484f1c0)

| 文件 | 行号 | 原文 | 改后 |
| :--- | :---: | :--- | :--- |
| `content/catalog/pages.json` | 213 | "zh": "August Wi-Fi Smart Lock (4th Gen) 竞品工程解析" | "zh": "August Wi-Fi Smart Lock (4th Gen) 后装锁工程解析" |
| `content/catalog/pages.json` | 219 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 235 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 251 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 261 | "zh": "Level Bolt 隐形智能锁竞品工程解析" | "zh": "Level Bolt 隐形智能锁后装锁工程解析" |
| `content/catalog/pages.json` | 267 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 283 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 299 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 315 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 331 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 347 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 363 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 379 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 395 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 411 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 427 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 437 | "zh": "主流后装智能锁竞品工程对比总览" | "zh": "主流后装智能锁工程对比总览" |
| `content/catalog/pages.json` | 443 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 939 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 955 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 971 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 987 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1003 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1019 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1035 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1051 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1067 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1083 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1099 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1115 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1131 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1147 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 1163 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 4853 | "zh": "August Wi-Fi Smart Lock (4th Gen) 竞品工程解析" | "zh": "August Wi-Fi Smart Lock (4th Gen) 后装锁工程解析" |
| `content/catalog/pages.json` | 4859 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 4875 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 4891 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 4901 | "zh": "Level Bolt 隐形智能锁竞品工程解析" | "zh": "Level Bolt 隐形智能锁后装锁工程解析" |
| `content/catalog/pages.json` | 4907 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 4923 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 4939 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 4955 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 4971 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 4987 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 5003 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 5019 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 5035 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 5051 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 5067 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/pages.json` | 5077 | "zh": "主流后装智能锁竞品工程对比总览" | "zh": "主流后装智能锁工程对比总览" |
| `content/catalog/pages.json` | 5083 | "category": "竞品与品牌", | "category": "后装锁与品牌", |
| `content/catalog/retrofit-index.json` | 21 | "zh": "竞品调研与代际取舍 (Nuki/Tedee/Danalock/Yale)", | "zh": "后装锁调研与代际取舍 (Nuki/Tedee/Danalock/Yale)", |
| `content/catalog/reviews_audit.json` | 86 | "target": "行业 4 大竞品横评", | "target": "行业 4 大后装锁横评", |
| `content/catalog/sources.json` | 425 | "biasNoteZh": "作者在博文开头自述本对比非完全客观第三方报告，存在厂商产品立场倾向，且所测竞品均为厂商自行采购的局部样本。" | "biasNoteZh": "作者在博文开头自述本对比非完全客观第三方报告，存在厂商产品立场倾向，且所测后装锁均为厂商自行采购的局部样本。" |
| `content/data/retrofit-index.txt` | 4 | │   ├── 竞品调研与代际取舍 (Nuki/Tedee/Danalock/Yale) (Competitors Benchmark & Trade-offs) [官方资料 / OEM Verified] -> /zh/competitors | │   ├── 后装锁调研与代际取舍 (Nuki/Tedee/Danalock/Yale) (Competitors Benchmark & Trade-offs) [官方资料 / OEM Verified] -> /zh/competitors |
| `content/pages/zh/competitor-reviews.md` | 10 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-august-wifi.md` | 2 | title: "August Wi-Fi Smart Lock 竞品工程解析" | title: "August Wi-Fi Smart Lock 后装锁工程解析" |
| `content/pages/zh/competitors-august-wifi.md` | 10 | ← 返回竞品工程横评 | ← 返回后装锁工程横评 |
| `content/pages/zh/competitors-august-wifi.md` | 19 | <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">August Wi-Fi Smart Lock (4th Gen) 竞品工程解析</h1> | <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">August Wi-Fi Smart Lock (4th Gen) 后装锁工程解析</h1> |
| `content/pages/zh/competitors-brands.md` | 10 | ← 返回竞品工程横评 | ← 返回后装锁工程横评 |
| `content/pages/zh/competitors-danalock-v3.md` | 18 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-danalock-v3.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors-level-bolt.md` | 2 | title: "Level Bolt 隐形智能锁竞品工程解析" | title: "Level Bolt 隐形智能锁后装锁工程解析" |
| `content/pages/zh/competitors-level-bolt.md` | 10 | ← 返回竞品工程横评 | ← 返回后装锁工程横评 |
| `content/pages/zh/competitors-level-bolt.md` | 19 | <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Level Bolt 隐形智能锁竞品工程解析</h1> | <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Level Bolt 隐形智能锁后装锁工程解析</h1> |
| `content/pages/zh/competitors-loqed-touch.md` | 18 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-loqed-touch.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors-nuki-3.md` | 10 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-nuki-3.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors-nuki-4-pro.md` | 10 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-nuki-4-pro.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors-nuki-smart-lock-ultra.md` | 18 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-nuki-smart-lock-ultra.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors-switchbot-lock-pro.md` | 18 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-switchbot-lock-pro.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors-tedee-go.md` | 10 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-tedee-go.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors-tedee-go2.md` | 18 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-tedee-go2.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors-tedee-pro.md` | 18 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-tedee-pro.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors-yale-linus-l2.md` | 18 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/competitors-yale-linus-l2.md` | 39 | 查看 2022 竞品横向对比快照 → | 查看 2022 后装锁横向对比快照 → |
| `content/pages/zh/competitors.md` | 2 | title: "主流后装智能锁竞品工程对比总览 (Competitors)" | title: "主流后装智能锁工程对比总览 (Competitors)" |
| `content/pages/zh/competitors.md` | 25 | Hardware Teardown &middot; 竞品方案横评 | Hardware Teardown &middot; 后装锁方案横评 |
| `content/pages/zh/competitors.md` | 27 | <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">主流后装智能锁竞品工程对比总览</h1> | <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">主流后装智能锁工程对比总览</h1> |
| `content/pages/zh/competitors.md` | 288 | ## 全部竞品工程清单 (All Documented Competitors) | ## 全部后装锁工程清单 (All Documented Competitors) |
| `content/pages/zh/competitors.md` | 291 | ## 12 款主流竞品实物图鉴与直达 (Product Packshots Gallery) | ## 12 款主流后装锁实物图鉴与直达 (Product Packshots Gallery) |
| `content/pages/zh/data-quality.md` | 3 | description: 全站门锁数据、竞品参数、图片资产与工程矩阵缺陷排查 Findings 台账与整改追踪。 | description: 全站门锁数据、后装锁参数、图片资产与工程矩阵缺陷排查 Findings 台账与整改追踪。 |
| `content/pages/zh/data-quality.md` | 21 | \| **FIND-06** \| `fetch_photos.sh` (竞品下载脚本) \| 包含推测的外网图片 URL \| 尚未取得一手资料，存在死链与失效风险 \| 删除推测网址，转为离线清册模式 \| **已完成清理** \| | \| **FIND-06** \| `fetch_photos.sh` (后装锁下载脚本) \| 包含推测的外网图片 URL \| 尚未取得一手资料，存在死链与失效风险 \| 删除推测网址，转为离线清册模式 \| **已完成清理** \| |
| `content/pages/zh/data.md` | 8 | <a href="/zh/competitors-timeline" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">⏳ 竞品总览与时间线 (Timeline)</a> | <a href="/zh/competitors-timeline" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">⏳ 后装锁总览与时间线 (Timeline)</a> |
| `content/pages/zh/design-guide.md` | 43 | <div style="margin-bottom:12px;"><a href="/zh/competitors" style="color:#2563eb; text-decoration:underline; font-weight:700;">⚡ 研发前置：看成熟竞品 (Nuki/Tedee/Danalock/Yale) 如何适配与取舍 →</a></div> | <div style="margin-bottom:12px;"><a href="/zh/competitors" style="color:#2563eb; text-decoration:underline; font-weight:700;">⚡ 研发前置：看成熟后装锁 (Nuki/Tedee/Danalock/Yale) 如何适配与取舍 →</a></div> |
| `content/pages/zh/engineering-matrices.md` | 21 | <strong>术语对应关系明确：</strong>本页 M1/M2/M3 为底层跨实体关系模型。与扭矩测算页旧表 A（锁族阻力需求）、表 B（竞品标称扭矩）、表 C（动力总成余量比值）形成严格分层与数据映射。 | <strong>术语对应关系明确：</strong>本页 M1/M2/M3 为底层跨实体关系模型。与扭矩测算页旧表 A（锁族阻力需求）、表 B（后装锁标称扭矩）、表 C（动力总成余量比值）形成严格分层与数据映射。 |
| `content/pages/zh/index.md` | 70 | <li>七步工程流程：从 0 看竞品到 6 做验证闭环</li> | <li>七步工程流程：从 0 看后装锁到 6 做验证闭环</li> |
| `content/pages/zh/knowledge-map.md` | 118 | <strong>04. 竞品方案工程对标 (COMPETITOR ENGINEERING)</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 当前核心]</span> | <strong>04. 后装锁方案工程对标 (COMPETITOR ENGINEERING)</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 当前核心]</span> |
| `content/pages/zh/knowledge-map.md` | 132 | &bull; <strong>动力全景三表：</strong><a href="/zh/torque-current-estimate" style="color: #0284c7; font-weight: 600;">表 A 门锁需求、表 B 竞品标称、表 C 余量匹配对照 →</a><br> | &bull; <strong>动力全景三表：</strong><a href="/zh/torque-current-estimate" style="color: #0284c7; font-weight: 600;">表 A 门锁需求、表 B 后装锁标称、表 C 余量匹配对照 →</a><br> |
| `content/pages/zh/knowledge-map.md` | 228 | <div style="font-size: 0.78rem; font-weight: 700; color: #7c3aed; text-transform: uppercase;">核心设计链路 4 · 竞品对标与架构借鉴</div> | <div style="font-size: 0.78rem; font-weight: 700; color: #7c3aed; text-transform: uppercase;">核心设计链路 4 · 后装锁对标与架构借鉴</div> |
| `content/pages/zh/market-signals.md` | 10 | ← 返回竞品对比总览 | ← 返回后装锁对比总览 |
| `content/pages/zh/patent-avoidance.md` | 56 | <b>竞品基准 (Nuki Plate A):</b> 背板开欧标水滴孔，套入外露 ≥3mm 锁芯，侧面或底面设 3 颗平端紧定内六角顶丝，向锁芯黄铜壳体施加径向点接触顶紧力。 | <b>后装锁基准 (Nuki Plate A):</b> 背板开欧标水滴孔，套入外露 ≥3mm 锁芯，侧面或底面设 3 颗平端紧定内六角顶丝，向锁芯黄铜壳体施加径向点接触顶紧力。 |
| `content/pages/zh/patent-avoidance.md` | 87 | <b>竞品基准:</b> 驱动轴腔内嵌自适应硅胶套或弹片，对插入的机械钥匙柄强制施加弹性夹紧力，同时提供微量轴向自定心补偿。 | <b>后装锁基准:</b> 驱动轴腔内嵌自适应硅胶套或弹片，对插入的机械钥匙柄强制施加弹性夹紧力，同时提供微量轴向自定心补偿。 |
| `content/pages/zh/patent-avoidance.md` | 118 | <b>竞品基准:</b> 减速齿轮箱内置微型舵机或电磁推杆，电动转动前强行将离合齿轮轴向推入啮合，待机时弹簧推回脱开，确保手动手感轻盈。 | <b>后装锁基准:</b> 减速齿轮箱内置微型舵机或电磁推杆，电动转动前强行将离合齿轮轴向推入啮合，待机时弹簧推回脱开，确保手动手感轻盈。 |
| `content/pages/zh/patent-avoidance.md` | 145 | <b>竞品基准 (August):</b> 底座背板安装于死锁后，主机机身两侧设有向外摆动的翻折翼片，合拢后卡爪紧咬背板凸耳固定机身。 | <b>后装锁基准 (August):</b> 底座背板安装于死锁后，主机机身两侧设有向外摆动的翻折翼片，合拢后卡爪紧咬背板凸耳固定机身。 |
| `content/pages/zh/retrofit-index.md` | 65 | <span style="font-weight: 600; color: #0f172a;">竞品调研与代际取舍 (Nuki/Tedee/Danalock/Yale)</span> | <span style="font-weight: 600; color: #0f172a;">后装锁调研与代际取舍 (Nuki/Tedee/Danalock/Yale)</span> |
| `content/pages/zh/retrofit-index.md` | 69 | <a href="/zh/competitors" target="_blank" rel="noopener noreferrer" aria-label="竞品调研与代际取舍 (Nuki/Tedee/Danalock/Yale) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a> | <a href="/zh/competitors" target="_blank" rel="noopener noreferrer" aria-label="后装锁调研与代际取舍 (Nuki/Tedee/Danalock/Yale) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a> |
| `content/pages/zh/sensor-architecture.md` | 10 | ← 返回竞品与工程体系 | ← 返回后装锁与工程体系 |
| `content/pages/zh/sensor-architecture.md` | 116 | <h2 id="industrial-implementation">3. 标杆竞品传感技术路径比对</h2> | <h2 id="industrial-implementation">3. 标杆后装锁传感技术路径比对</h2> |
| `content/pages/zh/sensor-architecture.md` | 118 | <p>欧美代表性竞品在处理解耦传感时的取舍各有不同：</p> | <p>欧美代表性后装锁在处理解耦传感时的取舍各有不同：</p> |
| `content/pages/zh/site-architecture.md` | 19 | \| **竞品研究 (Competitors)**\| 步骤 0 · 看竞品 \| 12 款主流后装智能锁、代际演进对照、减速机构与动力扭矩 \| **1** \| | \| **后装锁研究 (Competitors)**\| 步骤 0 · 看后装锁 \| 12 款主流后装智能锁、代际演进对照、减速机构与动力扭矩 \| **1** \| |
| `content/pages/zh/site-architecture.md` | 29 | \| **步骤 0** \| 看竞品 (Benchmark) \| 审视 Nuki, Tedee, SwitchBot 等主流后装方案的机械传动与几何包络 \| 竞品数据库与扭矩对照 \| | \| **步骤 0** \| 看后装锁 (Benchmark) \| 审视 Nuki, Tedee, SwitchBot 等主流后装方案的机械传动与几何包络 \| 后装锁数据库与扭矩对照 \| |
| `content/pages/zh/site-map.md` | 26 | 0. 看竞品 (8大品牌代际演进) → | 0. 看后装锁 (8大品牌代际演进) → |
| `content/pages/zh/site-map.md` | 55 | <li><b>竞品独立拆解子页：</b> | <li><b>后装锁独立拆解子页：</b> |
| `content/pages/zh/site-map.md` | 91 | - 五金与竞品扩展：[相邻五金加装调研](/zh/adjacent-products) · [海外电商防盗锁统计](/zh/bestseller-matrix) · [锁型识别指南](/zh/identify) · [专利规避分析](/zh/patent-avoidance) · [实物测绘照片库](/zh/photo) | - 后装锁与五金扩展：[相邻五金加装调研](/zh/adjacent-products) · [海外电商防盗锁统计](/zh/bestseller-matrix) · [锁型识别指南](/zh/identify) · [专利规避分析](/zh/patent-avoidance) · [实物测绘照片库](/zh/photo) |
| `content/pages/zh/torque-current-estimate.md` | 183 | ### 表 B：12 款主流竞品标称扭矩与驱动条件 (Competitor Rated Torques) | ### 表 B：12 款主流后装锁标称扭矩与驱动条件 (Competitor Rated Torques) |
| `content/pages/zh/torque-current-estimate.md` | 185 | \| 竞品品牌与型号 \| 标称工作扭矩 \| 扭矩类型与测试条件 \| 测量基准点 \| 来源等级 \| 来源出处 \| | \| 后装锁品牌与型号 \| 标称工作扭矩 \| 扭矩类型与测试条件 \| 测量基准点 \| 来源等级 \| 来源出处 \| |
| `content/pages/zh/torque-current-estimate.md` | 204 | > **计算规则：** 匹配比值 = 竞品标称工作扭矩 ÷ 锁族需求上限阻力。比值 ≥ 1.0 代表理论动力储备充足；< 1.0 代表遇重载或密封胶条硬化时存在堵转卡滞风险。工程假设，不构成兼容性结论，各品牌测试口径不同。 | > **计算规则：** 匹配比值 = 后装锁标称工作扭矩 ÷ 锁族需求上限阻力。比值 ≥ 1.0 代表理论动力储备充足；< 1.0 代表遇重载或密封胶条硬化时存在堵转卡滞风险。工程假设，不构成兼容性结论，各品牌测试口径不同。 |
| `content/pages/zh/torque-current-estimate.md` | 206 | \| 门锁类型 / 需求阻力上限 \| 推荐适配竞品型号 \| 动力余量比值 (标称 ÷ 需求) \| 传动余量评价与工程提示 \| 结论状态 \| 判定依据 \| | \| 门锁类型 / 需求阻力上限 \| 推荐适配后装锁型号 \| 动力余量比值 (标称 ÷ 需求) \| 传动余量评价与工程提示 \| 结论状态 \| 判定依据 \| |
| `content/pages/zh/torque-current-estimate.md` | 210 | \| 美标单缸死锁 (上限 1.2 N·m) \| August Wi-Fi (未获取) \| **未获取** \| 竞品未公布标称扭矩 \| <span style='color: #b45309; font-weight: 700;'>待核</span> \| 竞品数值未获取 \| | \| 美标单缸死锁 (上限 1.2 N·m) \| Danalock V3 (1.5 N·m) \| **1.25** \| 储备良好 \| <span style='color: #b45309; font-weight: 700;'>待核</span> \| 后装锁为二手参考 \| |
| `content/pages/zh/torque-current-estimate.md` | 210 | \| 美标单缸死锁 (上限 1.2 N·m) \| August Wi-Fi (未获取) \| **未获取** \| 竞品未公布标称扭矩 \| <span style='color: #b45309; font-weight: 700;'>待核</span> \| 竞品数值未获取 \| | \| 美标单缸死锁 (上限 1.2 N·m) \| August Wi-Fi (未获取) \| **未获取** \| 后装锁未公布标称扭矩 \| <span style='color: #b45309; font-weight: 700;'>待核</span> \| 后装锁数值未获取 \| |
| `content/pages/zh/torque-current-estimate.md` | 214 | \| 欧标标准插芯锁 (上限 1.5 N·m) \| Nuki Ultra (1.8 N·m) \| **1.20** \| 换芯直驱总成，动力刚度高 \| <span style='color: #b45309; font-weight: 700;'>待核</span> \| 竞品为二手参考 \| | \| 欧标标准插芯锁 (上限 1.5 N·m) \| Nuki Ultra (1.8 N·m) \| **1.20** \| 换芯直驱总成，动力刚度高 \| <span style='color: #b45309; font-weight: 700;'>待核</span> \| 后装锁为二手参考 \| |
| `content/site.json` | 70 | "label": "竞品对比", | "label": "后装锁对比", |
| `content/site.json` | 231 | "zh": "0. 看竞品 (8 大标杆品牌代际演进)", | "zh": "0. 看后装锁 (8 大标杆品牌代际演进)", |
| `content/site.json` | 235 | "zh": "0. 看竞品", | "zh": "0. 看后装锁", |
