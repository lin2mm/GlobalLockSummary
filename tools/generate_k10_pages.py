import json

# Replace list items with standard paragraphs or table to avoid parser bug
site_arch_zh = """---
title: 网站架构与旅程映射体系 (Site Architecture & Journey Map)
description: 梳理六大顶层导航、智能门锁后装研发七步闭环流程与站内核心工程索引树的严密映射关系。
---

# 网站架构与研发旅程映射体系

本页面全面呈现 GlobalLockSummary 网站的信息架构，清晰界定**六大顶层导航项**、**智能门锁后装研发七步闭环路径**以及**底层工程数据索引**之间的映射逻辑。

---

## 1. 六大顶层导航与七步工程闭环路径映射表

| 顶层导航栏目 | 对应工程阶段 | 核心交付功能与技术承载 | 最短点击深度 |
| :--- | :--- | :--- | :---: |
| **锁型图鉴 (Catalog)** | 阶段 1 · 认我的锁 | 75 款全球机械门锁卡片、8 大工业地理板块、锁舌/凸轮几何形态 | **1** |
| **选型向导 (Wizard)** | 阶段 1 · 认我的锁 | 交互式锁型识别逻辑树、21,952 种问答组合遍历 | **1** |
| **后装转接 (Adapters)** | 阶段 3 · 转接件设计 | 12 款 3D 打印与 CNC 拨桃/转轴转接套件、BOM 规范与制造公差 | **1** |
| **竞品研究 (Competitors)**| 阶段 0 · 看竞品 | 12 款主流后装智能锁、代际演进对照、减速机构与动力扭矩 | **1** |
| **数据中心 (Data Hub)** | 全流程底层支撑 | 统一工程矩阵 M1/M2/M3、事实库、数据质量审计报告与知识图谱 | **1** |
| **安装实录 (Installation)**| 阶段 5/6 · 装机测试 | 41 项真实门态工单、现场木工凿孔开槽实态与下沉阻力测试 | **1** |

---

## 2. 智能门锁后装研发 7 步标准闭环路径

| 流程阶段 | 阶段定位 | 核心工作内容 | 目标交付物 |
| :--- | :--- | :--- | :--- |
| **步骤 0** | 看竞品 (Benchmark) | 审视 Nuki, Tedee, SwitchBot 等主流后装方案的机械传动与几何包络 | 竞品数据库与扭矩对照 |
| **步骤 1** | 认锁型 (Identify) | 查明目标门锁的工业族谱（美标死锁、欧标槽型、日韩本缔等） | 锁型规格卡片 |
| **步骤 2** | 量尺寸 (Measure) | 提取偏心距、锁体厚度、锁舌行程与钥匙回转半径 | 五步测量基准图 |
| **步骤 3** | 估扭矩 (Torque & Powertrain) | 计算机械阻力、动力储备系数与电机齿轮箱减速比 | 扭矩储备计算表 |
| **步骤 4** | 造转接 (Fabrication) | 3D 打印 PETG / SLS / CNC 铝合金套筒，验证配合公差 | 转接件 BOM 清单 |
| **步骤 5** | 实机安装 (Fitting) | 结合门缝、胶条膨胀与下沉间隙进行现场挂载 | 安装施工避坑清单 |
| **步骤 6** | 门态传感与测试 (Testing) | 调试门框磁敏传感器、锁舌到位检测与防夹手软硬件保护 | 双闭环状态真值表 |
"""

site_arch_en = """---
title: Site Architecture & Journey Mapping (Site Architecture)
description: Formal mapping between the six primary navigation items, the 7-step retrofit engineering lifecycle, and internal data indices.
---

# Site Architecture & Engineering Journey Mapping

This document provides the canonical architectural mapping of GlobalLockSummary, bridging the **six primary navigation items**, the **7-step retrofit engineering lifecycle**, and the **underlying engineering indices**.

---

## 1. Primary Navigation to 7-Step Engineering Journey Mapping

| Primary Navigation Item | Retrofit Lifecycle Stage | Technical Scope & Core Deliverables | Click Depth |
| :--- | :--- | :--- | :---: |
| **Catalog (Gallery)** | Step 1 · Identify | 75 global lock mechanical cards across 8 regional blocks | **1** |
| **Wizard** | Step 1 · Identify | Interactive identification decision tree traversing 21,952 paths | **1** |
| **Adapters (BOM)** | Step 3 · Design Retrofit | 12 adapters for tailpieces/cams, BOM specifications & tolerances | **1** |
| **Competitors** | Step 0 · Benchmark | 12 mainstream retrofit smart locks, generational evolution & torque | **1** |
| **Data Hub** | Full Lifecycle Core | Unified matrices M1/M2/M3, facts catalog, data audit & knowledge map | **1** |
| **Installation Cases** | Step 5/6 · Field Test | 41 authentic installation cases, jobsite chiseling & door sag checks | **1** |

---

## 2. The 7-Step Retrofit Engineering Lifecycle

| Stage | Focus Area | Engineering Scope | Key Deliverables |
| :--- | :--- | :--- | :--- |
| **Step 0** | Benchmark | Analyze mechanical coupling, gearboxes, and volume envelopes | Competitors Database |
| **Step 1** | Identify | Determine target lock family (ANSI deadbolt, Euro DIN, Miwa) | Lock Specification Card |
| **Step 2** | Measure | Record backset, door thickness, deadbolt throw, key swing | 5-Step Measurement Guide |
| **Step 3** | Estimate Torque | Model mechanical resistance, powertrain reduction ratio | Torque Calculation Sheet |
| **Step 4** | Fabricate Adapters | Produce PETG / SLS / CNC couplings with strict tolerances | Adapter BOM & Specs |
| **Step 5** | Field Installation | Mount hardware accounting for weatherstrip and door sagging | Field Pitfall Checklist |
| **Step 6** | Sensing & Validation | Calibrate frame sensor module and deadbolt throw sensing | Dual-Loop Truth Table |
"""

with open("content/pages/zh/site-architecture.md", "w", encoding="utf-8") as f:
    f.write(site_arch_zh)

with open("content/pages/en/site-architecture.md", "w", encoding="utf-8") as f:
    f.write(site_arch_en)

# 2. /zh/data-quality.md & /en/data-quality.md
data_quality_zh = """---
title: 数据质量审计与缺陷纠偏台账 (Data Quality Audit)
description: 全站门锁数据、竞品参数、图片资产与工程矩阵缺陷排查 Findings 台账与整改追踪。
---

# 数据质量审计与缺陷纠偏台账

本台账严格记录全站数据审查中发现的问题、证据出处、建议动作与当前整改状态。

---

## 1. 缺陷核查与整改状态总台账 (Findings Table)

| Finding ID | 受影响记录 / 模块 | 缺陷类型与问题描述 | 来源与调查证据 | 建议修正动作 | 实际修正状态 |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **FIND-01** | `gallery.json` (US-27 与 US-28) | 重复记录与参数复制疑虑 | 无外网核实时无法确认独立性 | 标注“待核: 参数相同, 来源未核实” | **已更正标注** |
| **FIND-02** | `gallery.json` (75 款全量) | 早期统一占位符 requiredTorque `≥ 1.2 N·m` | 经排查为原型代码残留 | 从三表前台逻辑中彻底剥离 | **已完成剥离** |
| **FIND-03** | `competitors.json` (SwitchBot Lock Pro) | 标称扭矩宣称 ≥1.6 N·m 无一手记录 | 零售商宣称 20 kgf·cm 缺乏官方测试报告 | 降级为“未获取”，备注零售商宣称待核 | **已完成降级** |
| **FIND-04** | `competitors.json` (LOQED, Yale, Tedee) | 标称扭矩标“官方资料”但沙箱无法直连 | curl 测试阻断，无法验证一手出处 | 置信度评级降为 B，标注待联网核对 | **已完成降级** |
| **FIND-05** | `image_sources.json` (矢量示意图) | 原标“据 FCC 公开申报资料”且含旧 ID | 原标引 2AA2U-SLU01 为非一手来源 | 清除旧 ID，改标“本站示意”，加水印 | **已完成清洗** |
| **FIND-06** | `fetch_photos.sh` (竞品下载脚本) | 包含推测的外网图片 URL | 外网直连阻断或报 404/400 | 删除推测网址，转为离线清册模式 | **已完成清理** |
| **FIND-07** | `torque-current-estimate.md` (三表) | 表 A 包含 10 行假设，表 B 包含 6 行非官方 | 缺乏第三方物理台架数据 | 表 C 对照比值对应行严格同步标“待核” | **已完成对齐** |
| **FIND-08** | 门框独立传感电量公式 (Q_day) | 毫安 (mA) 与毫秒 (ms) 乘积未除以 3,600,000 | 物理量纲 $mA \times ms = \mu C$ | 登记至 Backlog (TSK-01)，待阶段 4 专项实施 | **已登记待办** |
"""

data_quality_en = """---
title: Data Quality Audit & Findings Ledger (Data Quality)
description: Comprehensive audit ledger tracking data findings, evidence sources, corrective actions, and rectification status.
---

# Data Quality Audit & Findings Ledger

This ledger documents data quality findings across the repository, investigation evidence, recommended actions, and rectification status.

---

## 1. Audit Findings & Rectification Ledger

| Finding ID | Affected Record / Module | Defect Description | Investigation Evidence | Recommended Action | Rectification Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **FIND-01** | `gallery.json` (US-27 & US-28) | Duplication / identical specs | Cannot verify independently offline | Mark as "Pending: identical specs, source unverified" | **Updated Notice** |
| **FIND-02** | `gallery.json` (75 records) | Uniform placeholder requiredTorque `≥ 1.2 N·m` | Early prototype residue | Decouple from all front-facing tables | **Decoupled** |
| **FIND-03** | `competitors.json` (SwitchBot Lock Pro) | Claimed torque ≥1.6 N·m without primary test | Retailer claims 20 kgf·cm without report | Downgrade to "Unacquired", retailer claim pending | **Downgraded** |
| **FIND-04** | `competitors.json` (LOQED, Yale, Tedee) | Labeled "Official" but unverified in sandbox | Outbound network blocked in sandbox | Downgrade confidence to B, mark pending verify | **Downgraded** |
| **FIND-05** | `image_sources.json` (Schematics) | Labeled "FCC filing" with legacy ID | Legacy ID was not primary source | Scrub legacy ID, label "Site Diagram", add watermark | **Sanitized** |
| **FIND-06** | `fetch_photos.sh` (Fetch scripts) | Contained speculative external URLs | Direct download blocked or failed | Scrub speculative URLs, switch to offline manifest | **Sanitized** |
| **FIND-07** | `torque-current-estimate.md` (Tables) | Table A has 10 hypotheses, Table B has 6 non-official | Lacks external physical bench data | Align Table C ratios strictly to display "Pending" | **Aligned** |
| **FIND-08** | Frame module energy formula (Q_day) | Product of mA and ms not divided by 3,600,000 | Dimensional physics conversion | Log into Backlog (TSK-01) for Stage 4 execution | **Logged Backlog** |
"""

with open("content/pages/zh/data-quality.md", "w", encoding="utf-8") as f:
    f.write(data_quality_zh)

with open("content/pages/en/data-quality.md", "w", encoding="utf-8") as f:
    f.write(data_quality_en)

print("Created /zh/site-architecture, /en/site-architecture, /zh/data-quality, /en/data-quality.")
