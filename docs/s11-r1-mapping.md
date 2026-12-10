# docs/s11-r1-mapping.md: 首页重构与导航迁移对应表 (S11-R1)

本文档记录 S11-R1 阶段按照 C+ 精简架构对原有首页及导航体系执行重构后的映射对应关系。

---

## 表一：旧首页模块 → 新位置 (含删除或合并说明)

| 旧首页模块名 | 旧页面主要内容/形式 | 新位置 / 处理策略 | 真实路由 / 目标锚点 | 变更说明与处理依据 |
| :--- | :--- | :--- | :--- | :--- |
| **平台定位语与核心分层** | 首页首屏顶部标题与定位语 | **保留**，置于首页首屏顶部 | 首页 (`/zh/index.html`) | 明确平台定位、提供内容与资料边界，建立访客第一认知。 |
| **全站搜索栏** | 位于任务卡与三条旅程之间 | **前移**，置于首屏三张入口卡正上方 | 首页搜索栏 (`#portals` 上方) → `/zh/search.html` | 满足“首屏顺序：定位 → 搜索框 → 三张入口卡”，提升检索效率。 |
| **三类角色任务卡** | 门锁识别、产品研发、全球数据库 3 张卡片 | **升级重构**，采用真实配图与固定标题规格 | 首页首屏三张入口卡 (`#portals`) | 挂接 `entry-field`、`entry-product`、`entry-industry`，直达三个任务落地页。 |
| **现场旅程 (5 步网格)** | 现场 5 步骤卡片网格堆叠 | **迁移/合并**，移入现场落地页 | `/zh/identify.html` | 首页仅保留现场入口卡；5 步骤归属现场专属落地页，避免首页过长。 |
| **产品旅程 (定位说明卡)** | 单张说明卡，外链至七步工程流程 | **迁移/合并**，移入产品落地页 | `/zh/design-guide.html` | 首页由产品入口卡直接分流至研发指南，消除首页中间冗余卡片。 |
| **行业旅程 (数据库层级路径)** | 5 级层级检索路径横向面包屑导航条 | **迁移/合并**，移入行业数据库落地页 | `/zh/locks/index.html` | 首页由行业入口卡直接分流至锁型图库，层级检索下沉至数据库页。 |
| **七步工程流程 (Pipeline Grid)** | 步骤 0~6 七张工程卡片网格 | **迁移/合并**，移入产品落地页唯一维护 | `/zh/design-guide.html#pipeline` | 避免在首页大篇幅展开方法论，归口为产品研发的核心主线。 |
| **全球机械锁资料库 (大篇幅)** | 指标卡 + 8 个大区展开列表 details | **精简重构**，改为第二屏总览紧凑网格 | 首页第二屏 (`#catalog`) + `/zh/locks/index.html` | 保留 8/17/75 真实指标与 8 板块紧凑卡，移除长篇展开 details，引导进入数据库。 |
| **工程工具与资源 (Tools Grid)** | 6 张辅助工程工具卡片网格 | **精简精炼**，保留 4 项核心支撑资源卡片 | 首页底部“工程支撑资源” (`#resources`) | 保留量测指南、扭矩估算、避坑实录与转接工具，其余通过站内导航访问。 |
| **竞品研究精选 (Spotlight Grid)** | 4 款主流商业智能锁图文推荐卡 | **完全移除** | 迁移至 `/zh/competitors.html` | 彻底移除首页商业竞品卡片堆叠，避免视觉杂乱，统归产品入口与竞品页。 |
| **数据置信度四档规范** | 四档置信度色标、图标与说明条 | **保留并紧凑化**，置于首页底部 | 首页底部 (`#confidence`) + `/zh/sources-confidence.html` | 保留工程资料可信度边界说明，提供分级体系细则直达链接。 |

---

## 表二：旧导航项 → 新位置 (含真实路由与是否存在)

| 旧导航项标签 (site.json / 顶部栏) | 对应语言 | 原有目标路径 | 新位置 / 呈现形式 | 真实路由 (目标地址) | 路由是否存在 (产物核实) | 状态说明 |
| :--- | :---: | :--- | :--- | :--- | :---: | :--- |
| **设计路径** | 中文 | `/zh/site-map.html` | 全局顶部主导航 | `/zh/site-map.html` | 存在 (`_site/zh/site-map.html`) | 保留，作为全站设计流程全景拓扑图索引。 |
| **竞品对比** | 中文 | `/zh/competitors.html` | 全局顶部主导航 | `/zh/competitors.html` | 存在 (`_site/zh/competitors.html`) | 保留（本提交暂保原名，t1 提交将统一改为后装锁）。 |
| **锁型图库** | 中文 | `/zh/index.html` (历史指回首页) | 全局顶部主导航 | `/zh/index.html` | 存在 (`_site/zh/index.html`) | 保留，导航中作为全站主入口图库基石。 |
| **现场实录** | 中文 | `/zh/field-issues.html` | 全局顶部主导航 | `/zh/field-issues.html` | 存在 (`_site/zh/field-issues.html`) | 保留，作为现场排雷的核心承接落地页。 |
| **数据与来源** | 中文 | `/zh/sources-confidence.html` | 全局顶部主导航 | `/zh/sources-confidence.html` | 存在 (`_site/zh/sources-confidence.html`) | 保留，四档置信度分级规范与各页审计状态。 |
| **转接工具** | 中文 | `/zh/adapters.html` | 全局顶部主导航 | `/zh/adapters.html` | 存在 (`_site/zh/adapters.html`) | 保留，BOM 转接件与安装配件清单。 |
| **Design Pipeline** | 英文 | `/en/site-map.html` | 全局顶部主导航 | `/en/site-map.html` | 存在 (`_site/en/site-map.html`) | 英文镜像对应项，保持完全同步。 |
| **Competitors** | 英文 | `/en/competitors.html` | 全局顶部主导航 | `/en/competitors.html` | 存在 (`_site/en/competitors.html`) | 英文镜像对应项，保持完全同步。 |
| **Lock Catalog** | 英文 | `/en/index.html` | 全局顶部主导航 | `/en/index.html` | 存在 (`_site/en/index.html`) | 英文镜像对应项，保持完全同步。 |
| **Field Records** | 英文 | `/en/field-issues.html` | 全局顶部主导航 | `/en/field-issues.html` | 存在 (`_site/en/field-issues.html`) | 英文镜像对应项，保持完全同步。 |
| **Data & Sources** | 英文 | `/en/sources-confidence.html` | 全局顶部主导航 | `/en/sources-confidence.html` | 存在 (`_site/en/sources-confidence.html`) | 英文镜像对应项，保持完全同步。 |
| **Adapters** | 英文 | `/en/adapters.html` | 全局顶部主导航 | `/en/adapters.html` | 存在 (`_site/en/adapters.html`) | 英文镜像对应项，保持完全同步。 |
| **搜索** | 中英通用 | 顶部右上角 search 按钮 | 全局顶部功能区 + 首页首屏输入框 | `/zh/search.html` | 存在 (`_site/zh/search.html`) | 全局导航保留搜索入口，首页首屏亦提供实体检索框。 |

---

## 表三：S11-R1b 首页微调补充映射表

| 调整项 | 对应元素/位置 | 调整前状态 | 调整后状态 (S11-R1b) | 真实路由目标 | 路由存在性核验 |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **数据库入口用户标签** | 第二屏全球数据库总览顶部 | 无明确人群视角标签 | 新增小标签：`全行业任何人`；说明文案统一为“收录全球锁型、品牌与结构资料，任何人都可以查询和探索。” | `/zh/locks/index.html` | 存在 (`_site/zh/locks/index.html`) |
| **任务入口卡交互与结构** | 首屏三张任务入口卡 | 底部独立按钮跳转，文字列表占比高 | 调整为“以图片为主”，整卡作为 `<a>` 链接包裹可点击，文字收敛为小标签、标题与一句话摘要；保留“规划中·未实现”标签与 alt 属性 | 现场 → `/zh/identify.html`<br>产品 → `/zh/design-guide.html`<br>行业 → `/zh/locks/index.html` | 全部存在 |
| **导航地图条：步骤 0** | 紧凑导航地图条节点 0 | 首页未直接展示流程条 | `0 看后装锁` (指向后装锁横评页) | `/zh/competitors.html` | 存在 (`_site/zh/competitors.html`) |
| **导航地图条：步骤 1** | 紧凑导航地图条节点 1 | 首页未直接展示流程条 | `1 认锁` (指向研发指南认锁章节) | `/zh/design-guide.html` | 存在 (`_site/zh/design-guide.html`) |
| **导航地图条：步骤 2** | 紧凑导航地图条节点 2 | 首页未直接展示流程条 | `2 查尺寸` (指向尺寸与公差基准页) | `/zh/dimension-reference.html` | 存在 (`_site/zh/dimension-reference.html`) |
| **导航地图条：步骤 3** | 紧凑导航地图条节点 3 | 首页未直接展示流程条 | `3 算扭矩与电流` (指向动力总成模型页) | `/zh/torque-current-estimate.html` | 存在 (`_site/zh/torque-current-estimate.html`) |
| **导航地图条：步骤 4** | 紧凑导航地图条节点 4 | 首页未直接展示流程条 | `4 配传感与门框` (指向状态感知与门框页) | `/zh/state-sensing.html` | 存在 (`_site/zh/state-sensing.html`) |
| **导航地图条：步骤 5** | 紧凑导航地图条节点 5 | 首页未直接展示流程条 | `5 保安全与合规` (指向驱动保护与合规页) | `/zh/drive-protection.html` | 存在 (`_site/zh/drive-protection.html`) |
| **导航地图条：步骤 6** | 紧凑导航地图条节点 6 | 首页未直接展示流程条 | `6 做验证与测试` (指向待核与测试清单页) | `/zh/open-items.html` | 存在 (`_site/zh/open-items.html`) |
| **导航地图条：全站地图** | 紧凑导航地图条末尾直达 | 首页未直接展示全站地图直达链接 | `查看全站地图 →` | `/zh/site-map.html` | 存在 (`_site/zh/site-map.html`) |
