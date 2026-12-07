import json

sitemap_md = """# 全站页面关系与工程师分级架构地图 (Site Map Architecture)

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
"""

with open('docs/SITE_MAP.md', 'w', encoding='utf-8') as f:
    f.write(sitemap_md)

# Public HTML markdown pages
sitemap_page_zh = """---
title: "全站工程页面关系地图与 7 步研发路径 (Site Map)"
description: "面向智能锁研发工程师的全站分级知识体系架构，提供从 L0 入口到 L3 溯源数据的完整页面拓扑与 7 步学习路径。"
slug: "site-map.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回首页
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">MAP &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">全站工程页面关系地图与分级导览</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    本站为全球后装智能锁研发设立了四级架构（L0 顶层入口、L1 七步学习路径、L2 深度详情页、L3 数据与来源溯源），帮助工程师快速定位设计所需的技术依据。
  </p>
</div>

<div style="background: #eff6ff; border: 1.5px solid #3b82f6; border-radius: 8px; padding: 16px; margin-bottom: 24px;">
  <div style="font-weight: 700; color: #1e40af; margin-bottom: 8px;">🚀 智能门锁后装研发 7 步标准闭环路径：</div>
  <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px; font-size: 0.88rem;">
    <a href="/zh/competitors" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      0. 看竞品 (8大品牌代际演进) →
    </a>
    <a href="/zh/design-guide" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      1. 认锁体 (3类锁型与排他红线) →
    </a>
    <a href="/zh/dimension-reference" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      2. 查尺寸 (安装包络与公差) →
    </a>
    <a href="/zh/torque-current-estimate" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      3. 算扭矩与电流 (动力总成模型) →
    </a>
    <a href="/zh/state-sensing" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      4. 配传感与门框 (状态检测) →
    </a>
    <a href="/zh/drive-protection" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      5. 保安全与合规 (逃生防火规范) →
    </a>
    <a href="/zh/open-items" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      6. 做验证与测试 (待核清单闭环) →
    </a>
  </div>
</div>

<h2 id="l2-details">L2 专业技术详情与图谱归档</h2>
<ul style="font-size: 0.9rem; color: #334155; line-height: 1.8;">
  <li><b>竞品独立拆解子页：</b>
    <a href="/zh/competitors-nuki-smart-lock-ultra">Nuki Ultra</a> ·
    <a href="/zh/competitors-tedee-pro">Tedee PRO</a> ·
    <a href="/zh/competitors-tedee-go">Tedee GO</a> ·
    <a href="/zh/competitors-tedee-go2">Tedee GO2</a> ·
    <a href="/zh/competitors-yale-linus-l2">Yale Linus L2</a> ·
    <a href="/zh/competitors-danalock-v3">Danalock V3</a> ·
    <a href="/zh/competitors-switchbot-lock-pro">SwitchBot Lock Pro</a> ·
    <a href="/zh/competitors-loqed-touch">LOQED Touch</a>
  </li>
  <li><b>锁型实拍图谱与本土指南：</b>
    <a href="/zh/euro-locks-catalog">欧洲 22 款实拍图谱</a> ·
    <a href="/zh/euro-locks-overview">欧洲门锁总览</a> ·
    <a href="/zh/japan-engravings">日本刻字速查</a> ·
    <a href="/zh/multipoint-locks">多点联动锁专项</a> ·
    <a href="/zh/indigenous-guides">本土机械锁辨别库</a>
  </li>
  <li><b>工程实录与避坑案例：</b>
    <a href="/zh/field-issues">现场实录 (工程实录与避坑汇编)</a>
  </li>
</ul>

<h2 id="l3-data">L3 数据资产与文献追溯</h2>
<ul style="font-size: 0.9rem; color: #334155; line-height: 1.8;">
  <li><a href="/zh/sources-confidence">来源可信度分级体系</a>：四档标签（官方资料、二手参考、工程假设、未获取）与评估准则</li>
  <li><a href="/zh/market-signals">企业规模与公开信号</a>：收录主流品牌公开增长指标与欧洲市场测算，不作无来源排名</li>
  <li><a href="/zh/competitor-reviews">全球外部对比与评测文献索引</a>：15 篇海内外独立评测、权威机构认证与厂商自述文献</li>
  <li><a href="/zh/data">原始数据中心与机读文件下载</a>：facts.json、catalog.json、timeline.json</li>
</ul>
"""

sitemap_page_en = """---
title: "Site Map & 7-Step Smart Lock Engineering Pipeline"
description: "Hierarchical architecture map for smart lock R&D engineers, structuring pages from L0 portals down to L3 data triangulation across the 7-step design pipeline."
slug: "site-map.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Home
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">MAP &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Engineering Site Map &amp; Hierarchical Directory</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    Structured across four levels (L0 Root, L1 7-Step Pipeline, L2 Technical Deep-Dive, L3 Data Triangulation) to guide engineers through rigorous retrofit design.
  </p>
</div>

<div style="background: #eff6ff; border: 1.5px solid #3b82f6; border-radius: 8px; padding: 16px; margin-bottom: 24px;">
  <div style="font-weight: 700; color: #1e40af; margin-bottom: 8px;">🚀 Standard 7-Step Retrofit Engineering Closed-Loop Pipeline:</div>
  <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px; font-size: 0.88rem;">
    <a href="/en/competitors" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      0. Competitors (8 Brands Evolution) &rarr;
    </a>
    <a href="/en/design-guide" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      1. Identify Lock (3 Types &amp; Red Lines) &rarr;
    </a>
    <a href="/en/dimension-reference" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      2. Dimension Specs (Installation Envelope) &rarr;
    </a>
    <a href="/en/torque-current-estimate" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      3. Torque &amp; Current (Powertrain Model) &rarr;
    </a>
    <a href="/en/state-sensing" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      4. State Sensing (Door Position Detection) &rarr;
    </a>
    <a href="/en/drive-protection" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      5. Safety &amp; Compliance (Fire &amp; Egress) &rarr;
    </a>
    <a href="/en/open-items" style="padding: 10px; background: #ffffff; border: 1px solid #bfdbfe; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">
      6. Verification (Open Items Checklist) &rarr;
    </a>
  </div>
</div>

<h2 id="l2-details">L2 Technical Specifications &amp; Catalogs</h2>
<ul style="font-size: 0.9rem; color: #334155; line-height: 1.8;">
  <li><b>Competitor Teardowns:</b>
    <a href="/en/competitors-nuki-smart-lock-ultra">Nuki Ultra</a> &middot;
    <a href="/en/competitors-tedee-pro">Tedee PRO</a> &middot;
    <a href="/en/competitors-tedee-go">Tedee GO</a> &middot;
    <a href="/en/competitors-tedee-go2">Tedee GO2</a> &middot;
    <a href="/en/competitors-yale-linus-l2">Yale Linus L2</a> &middot;
    <a href="/en/competitors-danalock-v3">Danalock V3</a> &middot;
    <a href="/en/competitors-switchbot-lock-pro">SwitchBot Lock Pro</a> &middot;
    <a href="/en/competitors-loqed-touch">LOQED Touch</a>
  </li>
  <li><b>Lock Catalogs &amp; Identification:</b>
    <a href="/en/euro-locks-catalog">European 22 Physical Locks</a> &middot;
    <a href="/en/euro-locks-overview">European Overview</a> &middot;
    <a href="/en/japan-engravings">Japan MIWA Engravings</a> &middot;
    <a href="/en/multipoint-locks">Multipoint Locks</a> &middot;
    <a href="/en/indigenous-guides">Indigenous Lock Database</a>
  </li>
  <li><b>Field Engineering &amp; Pitfalls:</b>
    <a href="/en/field-issues">Field Engineering Records &amp; Pitfalls</a>
  </li>
</ul>

<h2 id="l3-data">L3 Data Assets &amp; Literature Triangulation</h2>
<ul style="font-size: 0.9rem; color: #334155; line-height: 1.8;">
  <li><a href="/en/sources-confidence">Sources &amp; Confidence Framework</a>: 4-tier labeling standards</li>
  <li><a href="/en/market-signals">Enterprise Scale &amp; Public Signals</a>: Public growth metrics and European market estimates</li>
  <li><a href="/en/competitor-reviews">Global Competitor Reviews &amp; Literature Index</a>: 15 curated teardowns and lab audits</li>
  <li><a href="/en/data">Data Hub &amp; Downloads</a>: facts.json, catalog.json, timeline.json</li>
</ul>
"""

with open('content/pages/zh/site-map.md', 'w', encoding='utf-8') as f:
    f.write(sitemap_page_zh)

with open('content/pages/en/site-map.md', 'w', encoding='utf-8') as f:
    f.write(sitemap_page_en)

print("Generated docs/SITE_MAP.md, zh/site-map.md and en/site-map.md!")
