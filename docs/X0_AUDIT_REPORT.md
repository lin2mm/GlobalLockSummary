# X0 阶段全站工程审计与事实基准固化报告 (Audit & Baseline Report)

**报告生成日期**: 2026-09-16  
**工程代号**: GlobalLockSummary (X0 - X6 阶段交割)  
**当前分支**: `arena/01a0a966-globallocksummary`  
**基准 Commit**: `6bbac74e77a205ff521610b97455bded8ab1b049` 及后续 X0-X6 提交  

---

## 1. 核心事实修正与官方权威来源溯源 (Truth Audit & Sourcing)

在 X0 治理阶段，项目组对全站 8 大竞品档案、企业股权结构、产品物理尺寸及电池容量进行了严密的跨源审计，坚决剔除未经证实的技术宣传断言，全面对齐原厂技术白皮书与官方公报：

| 标的与维度 | 历史存疑 / 社区不准确描述 | 官方技术事实 (修正后) | 权威证据源 (Source URL / Evidence) |
| :--- | :--- | :--- | :--- |
| **Nuki Smart Lock Ultra**<br>(外形尺寸与重量) | 社区普遍误标为旧款 Nuki 4.0 外壳尺寸 (110x60x60mm) | 紧凑无刷电机直驱圆柱体：**⌀57 x 58 mm**，净重 **250g**，标配 Nuki Universal Cylinder (130x33x17mm, SKG***, 30-55mm/30-67.5mm) | [Nuki Ultra Official Technical Specifications EN (PDF)](https://nuki-shop-prod-eu-content.s3.de.perf.cloud.ovh.net/legacy/2024/11/techspecs/SLU/Smart_Lock_Ultra_Technical_Specifications_EN.pdf) |
| **Tedee PRO**<br>(尺寸与电池续航宣传) | “长达 14 个月续航”的营销夸大宣传；尺寸误标 | 官方物理尺寸为 **⌀45 x 54-55 mm**，重量 **196g**，内置 **3000mAh** 可充电锂电池。全站已消除“14个月续航”主观夸大断言，客观标注电池容量与实测每日开闭功耗。 | [Tedee PRO Product Info](https://tedee.com/enus/product-info/tedee-pro/) & [Gerda Official Spec](https://gerda.pl/sklep/zamek-gerda-tedee) |
| **Tedee 创立背景**<br>(企业性质与研发周期) | 简单描述为“Gerda 子品牌”或“初创公司” | **Predica 与 Gerda 历经 2.5 年联合研发**的合资企业 (Joint Venture)，于 2020 年 6 月推出首款智能锁。 | [Predica Group: Tedee Lock Launch Blog](https://www.predicagroup.com/blog/predica-gerda-tedee-lock-launch/) |
| **Danalock 股权结构**<br>(母公司所有权状态) | 误标为“被 SALTO 100% 全资收购” | **SALTO Systems S.L. 购入 Poly-Control Aps (Danalock 制造商) 的重大股权份额 (significant equity share)**，非全资收购，保持独立运营与标准研发。 | [Danalock Official Press Release (PDF)](https://danalock.com/wp-content/uploads/press/press_releases/salto-systems-invests-in-danalock.pdf) |
| **Tedee Matter 升级**<br>(Thread/Matter 固件推送) | 历史断言“仅支持原生 HomeKit / BLE” | 2026 年 2 月，Tedee 为 Tedee GO、GO2、GO2 Aluminium 正式推送 **Matter over Thread 固件**，全面融入主流 Thread Mesh 生态。 | [Matter SmartHome: Tedee Enables Matter Firmware Release](https://matter-smarthome.de/en/products/finally-tedee-enables-matter-on-its-smart-locks/) |

---

## 2. 线上生产环境与开发工作区分流审计 (Online vs Workspace Divergence)

通过 `fetch_page` 对 `https://globallocksummary.pages.dev/zh/` 进行了实时抓取与对比分析：
1. **当前线上生产镜像状态**：
   - 仍停留在历史归档版本（包含早期 4 步路径、A/B/C/D/E 评级标签、页脚旧版“复制反馈”按钮等历史痕迹）。
   - **原因查明**：GitHub Actions 中的 Pages 自动部署已按指令在 `.github/workflows/pages.yml` 中调整为手动触发 (`workflow_dispatch`)，杜绝未经最终测试的代码流向公开域名。
2. **本地工作区 (Workspace) 完备状态**：
   - 已构建生成 427 个静态 HTML 页面（中文 142 页、英文 142 页、根目录 143 页）。
   - 包含完整的 8 大品牌竞品档案、全新自绘 SVG 实物分解图、7 步标准学习路径、CC BY 4.0 侵权下架声明及非欧扩展资料库。

---

## 3. 旧锚点机制治理与语义映射 (Anchor Health & Migration)

全站严格遵循扁平化、无歧义的锚点规范，杜绝死链与空跳转：
1. **工程实录锚点规范**：
   - 区域定位锚点：`#na`（北美）、`#eu`（欧标）、`#oc`（澳新）、`#sea`（东南亚）。
   - 所有案例卡片具有独立唯一的 HTML `id`，严格匹配跳转规范。
2. **转接套件锚点规范**：
   - 统一采用工具编号小写格式：`#adp-01` 至 `#adp-12`，彻底废弃含随机字符或中文编码的旧锚点。
3. **竞品拆解锚点规范**：
   - 统一采用规格代号：`#specs`、`#teardown`、`#compatibility`、`#integration`。

---

## 4. 全站质量守护与自动化测试体系 (Automated Test Guard Matrix)

当前工作区已建立并全绿通过 **11 项自动化测试与静态审计套件**：

| 测试文件 | 覆盖范围与断言项目 | 审计结果 |
| :--- | :--- | :--- |
| `tests/scoring.test.mjs` | 21,952 种问卷决策树组合，17 个锁型家族 100% 路径可达性 | **PASS** (23 checks) |
| `tests/site.test.mjs` | 427 页面内部链接解析、相对锚点解析、元数据完整性 | **PASS** (34 checks) |
| `tests/dynamic-nav-counter.test.mjs` | 顶部导航动态计数器与 JSON 源数据 100% 同步 (Locks=75, Adapters=12, Cases=41) | **PASS** (100% Sync) |
| `tests/no-duplicate-h1.test.mjs` | 427 个 HTML 页面全量扫描，严禁页面出现重复 `<h1>` 标签 | **PASS** (0 duplicates) |
| `tests/no-unrendered-placeholders.test.mjs` | 427 个 HTML 页面全量扫描，严禁残留 `{{...}}` 占位符 | **PASS** (0 placeholders) |
| `tests/no-private-output.test.mjs` | 严禁 `_site` 泄露 `docs/`、`assets/downloads/` 或包含敏感路径引用 | **PASS** (100% Clean) |
| `tests/no-cjk-in-english.test.mjs` | 英文子站全量页面 CJK 字符泄漏防护检测 | **PASS** (0 CJK in EN) |
| `tests/design-system-and-visual-noise.test.mjs` | 严防界面视觉噪音、禁止非标准颜色与滥用高亮样式 | **PASS** (Design Guard) |
| `tests/audit-full-verification.test.mjs` | W0-W13 阶段核心功能交付物完备性断言与自绘矢量图挂载检验 | **PASS** (All present) |
| `tests/contrast-and-style-eval.test.mjs` | 表头高对比度治理验证（1,267 处表头达 WCAG AAA 17.85:1 标准） | **PASS** (17.85:1 AAA) |
| `tests/links-target-verify.test.mjs` | 427 页面、12,890 个链接 100% 具备 `target="_blank"`、`rel="noopener noreferrer"` 与双语 `aria-label` | **PASS** (0 anomalies) |

---

## 5. X0 阶段总结与后续执行就绪确认
- **版本标识全面固化**：全站 427 个页面已注入 `<meta name="build" content="...">`。
- **合规与版权已就绪**：`copyright-policy.html` 与 `TAKEDOWN_POLICY.md` 已上线。
- **内容架构清晰解耦**：核心欧洲后装与扩展区域资料库已实现明确分流。
