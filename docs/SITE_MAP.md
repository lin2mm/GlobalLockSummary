# 全站页面关系与工程师分级架构地图 (Site Map Architecture)

本架构将全站 406 个静态编译页面按软件工程认知负荷与硬件研发实施阶段严格划分为四级（L0 至 L3），形成清晰的闭环学习与研发链条。

---

## 1. 架构分级模型

- **L0 顶层入口 (Root & Portal)**：
  - 核心页面：首页 (`/zh/` 与 `/en/`)、全站地图 (`/zh/site-map` 与 `/en/site-map`)
  - 核心功能：确立研发心智模型，提供 7 步标准研发路径导航。
- **L1 标准学习路径步骤页 (The 7-Step Design Pipeline)**：
  - 第 0 步：看竞品 (`/zh/competitors`)
  - 第 1 步：认锁体 (`/zh/design-guide`)
  - 第 2 步：查尺寸 (`/zh/dimension-reference`)
  - 第 3 步：算扭矩与电流 (`/zh/torque-current-estimate`)
  - 第 4 步：传感与门框模块 (`/zh/state-sensing` & `/zh/frame-module`)
  - 第 5 步：驱动保护与合规 (`/zh/drive-protection`)
  - 第 6 步：验证与待核 (`/zh/open-items`)
- **L2 专业技术详情与归档页 (Engineering Deep Dive)**：
  - 竞品独立拆解子页：`competitors-nuki-smart-lock-ultra`, `competitors-tedee-pro`, `competitors-tedee-go`, `competitors-tedee-go2`, `competitors-yale-linus-l2`, `competitors-danalock-v3`, `competitors-switchbot-lock-pro`, `competitors-loqed-touch`
  - 锁型图库与本土指南：`euro-locks-catalog`, `euro-locks-overview`, `japan-engravings`, `multipoint-locks`, `indigenous-guides`
  - 现场实录：`field-issues` (合并工程实录与避坑案例)
  - 机械转接件：`adapters`
- **L3 数据资产与文献追溯页 (Assets & Triangulation)**：
  - 来源与可信度：`sources-confidence`
  - 市场公开信号：`market-signals`
  - 外部对比评测索引：`competitor-reviews`
  - 数据中心与下载：`data`

---

## 2. 7 步学习路径导航矩阵

| 步骤编号 | 阶段目标 | 工程师读完能获得什么 | 核心承载页面 | 推荐阅读时长 |
| :---: | :--- | :--- | :--- | :---: |
| **Step 0** | **看竞品** | 掌握全球 8 大标杆品牌代际演进、结构选型与扭矩测试口径 | `/zh/competitors` | 15 分钟 |
| **Step 1** | **认锁体** | 准确识别欧标、美标、日标锁体架构及不可改装的排他红线 | `/zh/design-guide` | 20 分钟 |
| **Step 2** | **查尺寸** | 掌握锁芯凸出量、背距 PZ、门缝间隙与执手避让包络基准 | `/zh/dimension-reference` | 15 分钟 |
| **Step 3** | **算扭矩** | 建立直流电机在不同电池方案下的转速-扭矩-电流推导模型 | `/zh/torque-current-estimate` | 25 分钟 |
| **Step 4** | **配传感** | 规划门磁传感器、陀螺仪与门框配合模块的布设公差 | `/zh/state-sensing` | 15 分钟 |
| **Step 5** | **保安全** | 满足欧标逃生、防火门规范、Kelvin 采样与堵转电流切断 | `/zh/drive-protection` | 20 分钟 |
| **Step 6** | **做验证** | 对照全站待核清单完成实验室与实装环境的闭环测试 | `/zh/open-items` | 15 分钟 |
