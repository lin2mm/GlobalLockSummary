import os

os.makedirs("docs", exist_ok=True)

# 1. docs/GlobalLockSummary_Project_Strategy_and_Roadmap.md
strategy_content = """# GlobalLockSummary — 产品愿景与三阶段演进发展战略 (Project Strategy & Roadmap)

**版本号：** v2.0 (2026-09-16 / 2026-12-08)  
**项目定位：** 全球机械门锁开放工程知识库与免换锁智能加装标准体系

---

## 1. 三阶段演进定义 (Three-Stage Strategy)

```text
┌────────────────────────────────────────────────────────────────────────┐
│ Stage 1 (当前核心聚焦 · Global Lock Knowledge Base)                    │
│ 1. 锁型识别  2. 尺寸标准化  3. 机械兼容性  4. 竞品标杆  5. 动力扭矩与电机│
├────────────────────────────────────────────────────────────────────────┤
│ Stage 2 (中期演进 · Smart Lock Engineering Platform)                   │
│ 传感架构 · 驱动与安全保护 · 转接件 BOM · 现场实录 · CAD 库 · 测试数据库 │
├────────────────────────────────────────────────────────────────────────┤
│ Stage 3 (远期愿景 · Global Lock Intelligence Infrastructure)           │
│ AI 视觉识别 · 自动化兼容分析 · 门锁开放 API · 智能决策辅助 · 第三方集成 │
└────────────────────────────────────────────────────────────────────────┘
```

### Stage 1 — 当前聚焦 (Current Active Focus)
**核心目标：** 建立全球最严谨、可靠、具备尺寸公差与动力学依据的机械门锁知识库。
- **重点一：全球锁型识别 (Global Lock Identification)：** 建立 8 大工业板块、17 锁族、75 款门锁卡片体系。
- **重点二：机械尺寸标准化 (Mechanical Dimension Standardization)：** Backset、PZ、Cylinder A/B、门厚与门缝公差标准。
- **重点三：机械兼容性评定 (Mechanical Compatibility)：** 扁轴、拨桃、旋钮接口的免打孔无损加装边界。
- **重点四：竞品工程对标 (Competitor Engineering Benchmark)：** 8 大品牌 12 款主流标杆产品拆解与物理特性。
- **重点五：电机动力与扭矩核算 (Motor & Powertrain Design)：** 阻力需求基准、标称扭矩与传动余量全景三表。

### Stage 2 — 中期演进 (Smart Lock Engineering Platform)
将静态知识库扩展为完整的硬件开发工程协作平台（内容保留可访问，前台样式弱化标注规划中）：
- 状态感知模块（门磁/微动触点/TMR/微瓦功耗预算）
- 驱动保护与逃生安全合规（防夹限流、紧急机械离合、防火门规范）
- 转接件与生产制造库（12 款转接件 BOM、注塑与 CNC 制造工艺、装配公差）
- 一线现场实录（41 篇一线工单、天地钩偏心防坑）
- 真实工程测试数据库（台架拉压测试、回转疲劳测试）

### Stage 3 — 远期愿景 (Global Lock Intelligence Infrastructure)
作为门锁智能化的基础设施（未来规划，不作为已实现产品宣称）：
- AI 拍照视觉锁型识别
- AI 自动化结构改装兼容性推导
- 面向智能家居生态的全球锁具开放数据 API
- 自动化工程决策支持与第三方硬件生态接入

---

## 2. 六大执行优先级路线图 (Six Execution Priorities)

1. **Priority 1 — 数据质量与事实审计 (Data Quality Audit)：**
   全面清理无来源声称，消除统一模板占位符对实测数据的干扰，完成数据分级。
2. **Priority 2 — 统一数据关系联通 (Unified Data Relationships)：**
   以 `lock_model_id` 联通 17 锁族、75 款门锁卡片、12 款转接件与 12 款竞品。
3. **Priority 3 — 物理工程测试台架构建 (Physical Engineering Validation)：**
   建立真实回转阻力、卡阻峰值、堵转电流与耐候形变的实测数据库。
4. **Priority 4 — 交互式工程测算工具 (Engineering Calculators)：**
   完善电机选型算力器、电池理论服役期评估模型与转接件自动推荐规则。
5. **Priority 5 — AI 智能辅助原型 (AI Engineering Assistant)：**
   基于结构化数据实现锁型查询、排他条件判定与工程选型报告自动导出。
6. **Priority 6 — 全球数据库实地扩充 (Global Database Expansion)：**
   依托真实物理样件持续扩充高潜力和特殊新兴市场的门锁标准。
"""

with open("docs/GlobalLockSummary_Project_Strategy_and_Roadmap.md", "w", encoding="utf-8") as f:
    f.write(strategy_content)

# 2. docs/Execution_Backlog.md
backlog_content = """# GlobalLockSummary 任务执行储备表 (Execution Backlog)

| 任务 ID | 任务模块与描述 | 优先级 | 规划阶段 | 依赖条件 | 当前状态 | 验收标准 / 证据产出 |
| :--- | :--- | :---: | :---: | :--- | :---: | :--- |
| **TSK-01** | 门框传感模块电量公式量纲修正 | P1 | Stage 2 | 独立审查 | **待办 (Backlogged)** | 修正 $Q_{day}$ 除以 3,600,000 量纲，核算理论天数 |
| **TSK-02** | 关键工程参数证据卡片 (Evidence Cards) | P1 | Stage 1 | 实体模型 | **待办 (Backlogged)** | 各核心参数显示来源级别、测试方法与样本数 |
| **TSK-03** | 竞品实物高清图公网批量抓取与本地落盘 | P2 | Stage 1 | 外部网络访问 | **待办 (待公网环境运行)** | 运行 `tools/fetch_photos.sh` 抓取并执行 `ingest_photos.py` |
| **TSK-04** | 门锁实测阻力台架数据集录入 (Matrix M2) | P2 | Stage 2 | 线下实验台架 | **规划中 (Planned)** | 录入 75 款门锁真实扭矩，替代默认 1.2 占位符 |
| **TSK-05** | 转接件 CAD 3D 模型与 STEP 档案上线 | P3 | Stage 2 | 机械设计完稿 | **规划中 (Planned)** | 为 12 款转接件提供开源 3D 图纸下载 |
| **TSK-06** | AI 视觉拍照认锁原型接口开发 | P4 | Stage 3 | 图像数据集打标 | **远期愿景 (Vision)** | 支持门锁正面与侧面照片特征向量检索 |
"""

with open("docs/Execution_Backlog.md", "w", encoding="utf-8") as f:
    f.write(backlog_content)

# 3. docs/Information_Architecture.md
ia_content = """# GlobalLockSummary 信息架构与导航映射规范 (Information Architecture)

> **三大核心概念严密隔离原则：**
> 1. **公开站点地图 (Public Website Sitemap)：** 真实暴露给最终用户与搜索引擎的 URL 集合。
> 2. **用户任务旅程 (User Journey)：** 引导非专业用户完成从“认锁”到“量测”再到“改装评估”的任务快捷入口。
> 3. **内部知识索引树 (Internal Knowledge Index)：** 工程底层对结构化机械参数、BOM 与证据链的存储目录结构。

---

## 1. 六大主导航与七步工程工序精确映射表

| 顶部主导航 (User Entry Point) | 对应工程工序 (Engineering Workflow) | 职责定位与核心承接路径 |
| :--- | :--- | :--- |
| **Design Path (设计路径)** | Step 0 ~ Step 6 (研发全闭环) | `/zh/design-guide`<br>指导工程师把握力矩支点、离合保护、租客无损与 7 步闭环路线 |
| **Competitors (竞品横评)** | Step 0 (竞品标杆研究) | `/zh/competitors`<br>8 品牌 12 款主流智能锁方案参数、扭矩、安装透视对比 |
| **Lock Catalog (锁型图库)** | Step 1 ~ Step 2 (识别与量测) | `/zh/locks` 及 `/zh/locks/table`<br>75 款门锁实态卡片、17 大锁族尺寸公差、Backset/PZ 快速过滤 |
| **Field Issues (现场实录)** | Step 1 ~ Step 6 (排查与避坑) | `/zh/field-issues`<br>41 个一线工单实录，门扇下沉、胶条膨胀与偏心卡死防坑排查 |
| **Sources & Data (数据中心)** | Step 0 ~ Step 6 (证据与底表) | `/zh/data-hub`<br>四级来源可信度体系、全站机器可读 JSON/CSV 数据底表镜像 |
| **Adapters (转接机构)** | Step 1 ~ Step 6 (物理改装实现) | `/zh/adapters`<br>12 款主流免打孔转接件 BOM、装配公差与候选制造工艺分析 |
"""

with open("docs/Information_Architecture.md", "w", encoding="utf-8") as f:
    f.write(ia_content)

# 4. docs/Data_Model_and_Relationships.md
dm_content = """# GlobalLockSummary 统一数据模型与实体关系架构 (Data Model & Relationships)

## 1. 核心实体定义表

| 实体名称 | 实体唯一主键 | 承载文件位置 | 关键属性 | 关系说明 |
| :--- | :--- | :--- | :--- | :--- |
| **Lock Model** | `lock_model_id` | `gallery.json` | 区域代码、大类、尺寸、照片类型 | 核心连接主键，1:N 关联测试与转接件 |
| **Lock Family** | `lock_family_id` | `lock-families/*.json` | 官方标准、典型 Backset、阻力范围 | 锁具分类法顶级父节点 (17 个锁族) |
| **Competitor Product**| `product_id` | `competitors.json` | 标称扭矩、电机类型、供电方案 | 12 款主流竞品标杆 |
| **Hardware Adapter** | `adapter_id` | `adapters-bom.json` | 接口类型、材质、制造工艺 | 12 款机械改装转接件 |
| **Field Case** | `case_id` | `installation-cases.json` | 卡阻模式、解决方案、现场实录图 | 41 篇一线现场工单分析 |
| **Source Citation** | `source_id` | `sources.json` | 来源级别、URL、出版年份 | 四级来源认证凭据 |
| **Image Asset** | `asset_id` | `image_sources.json` | 许可状态、作者、图片类型 | 严格区分实物照片与自绘示意图 |
"""

with open("docs/Data_Model_and_Relationships.md", "w", encoding="utf-8") as f:
    f.write(dm_content)

print("Generated Strategy, Backlog, IA, and Data Model markdown documents in docs/")
