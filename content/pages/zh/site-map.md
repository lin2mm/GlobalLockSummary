---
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

<div class="overview-header" style="background: #0B1D47; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">全站工程页面关系地图与架构导览</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    直观呈现三大角色任务入口、底层全球锁具数据库共享底座、7 步后装研发工程流程及全站四级知识拓扑，让工程师一键直达核心技术依据。
  </p>
</div>

<!-- 可视化板块 1: 三个入口与全球数据库底座关系示意 -->
<section style="margin-bottom: 2rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.25rem;">
  <h2 style="margin: 0 0 0.5rem; font-size: 1.15rem; font-weight: 800; color: #0B1D47;">🏛️ 三大任务入口与数据库底座架构关系</h2>
  <p style="margin: 0 0 1rem; font-size: 0.88rem; color: #475569;">全站分为三大业务任务入口，底层统一依托同一个全球机械锁数据库共享底座：</p>

  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1rem; margin-bottom: 1.25rem;">
    <!-- 现场入口 -->
    <div style="border: 1px solid #cbd5e1; border-top: 3px solid #0B1D47; border-radius: 6px; padding: 1rem; background: #f8fafc;">
      <div style="font-size: 0.72rem; font-weight: 700; color: #475569; margin-bottom: 0.25rem;">现场安装人员</div>
      <h3 style="font-size: 1rem; font-weight: 700; margin: 0 0 0.5rem;"><a href="/zh/identify.html" style="color: #0B1D47; text-decoration: none;">现场 · 我眼前的这把锁 →</a></h3>
      <p style="font-size: 0.82rem; color: #334155; margin: 0 0 0.5rem;">特征排查向导、量测基准与现场排雷避坑。</p>
      <div><span style="font-size: 0.72rem; background: #e2e8f0; color: #475569; padding: 2px 6px; border-radius: 4px; font-weight: 600;">拍照识别：规划中·未实现</span></div>
    </div>

    <!-- 产品入口 -->
    <div style="border: 1px solid #cbd5e1; border-top: 3px solid #0B1D47; border-radius: 6px; padding: 1rem; background: #f8fafc;">
      <div style="font-size: 0.72rem; font-weight: 700; color: #475569; margin-bottom: 0.25rem;">机械与产品工程师</div>
      <h3 style="font-size: 1rem; font-weight: 700; margin: 0 0 0.5rem;"><a href="/zh/design-guide.html" style="color: #0B1D47; text-decoration: none;">产品 · 我要研发一款智能锁 →</a></h3>
      <p style="font-size: 0.82rem; color: #334155; margin: 0;">7 步研发闭环、标杆动力拆解、公差矩阵与电机选型。</p>
    </div>

    <!-- 行业入口 -->
    <div style="border: 1px solid #cbd5e1; border-top: 3px solid #0B1D47; border-radius: 6px; padding: 1rem; background: #f8fafc;">
      <div style="font-size: 0.72rem; font-weight: 700; color: #475569; margin-bottom: 0.25rem;">技术决策与研究人员</div>
      <h3 style="font-size: 1rem; font-weight: 700; margin: 0 0 0.5rem;"><a href="/zh/locks/index.html" style="color: #0B1D47; text-decoration: none;">行业 · 我要研究全球锁具市场 →</a></h3>
      <p style="font-size: 0.82rem; color: #334155; margin: 0;">8 大工业板块基准、17 个锁族标准与 DIN/ANSI 规范。</p>
    </div>
  </div>

  <!-- 共享底座 -->
  <div style="border: 1.5px dashed #0B1D47; border-radius: 6px; padding: 1rem 1.25rem; background: #f1f5f9; text-align: center;">
    <div style="font-size: 0.75rem; font-weight: 800; color: #475569; letter-spacing: 0.05em;">全行业任何人 · 共享公共底座</div>
    <div style="font-size: 1.1rem; font-weight: 800; color: #0B1D47; margin: 0.25rem 0;">
      <a href="/zh/locks/index.html" style="color: #0B1D47; text-decoration: underline;">全球机械锁数据库 (Global Lock Database)</a>
    </div>
    <div style="font-size: 0.85rem; color: #334155;">收录全球 8 大工业板块 · 17 个标准化锁族 · 75 款门锁图鉴实体与参数速查矩阵</div>
  </div>
</section>

<!-- 可视化板块 2: 7 步研发流程图 (节点即链接) -->
<section style="margin-bottom: 2rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.25rem;">
  <h2 style="margin: 0 0 0.5rem; font-size: 1.15rem; font-weight: 800; color: #0B1D47;">🚀 智能门锁后装研发 7 步工程流程图</h2>
  <p style="margin: 0 0 1rem; font-size: 0.88rem; color: #475569;">研发执行的标准化闭环链路，点击各节点即可直达对应工程落地页：</p>

  <div style="display: flex; flex-direction: column; gap: 0.75rem;">
    <!-- 桌面网格 / 移动端自适应流程卡 -->
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 0.75rem;">
      <a href="/zh/competitors.html" style="display: block; padding: 0.75rem 1rem; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 4px; text-decoration: none; color: inherit;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #0B1D47;">步骤 0 · 调研</div>
        <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a;">0 调研后装产品 →</div>
        <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">标杆品牌代际演进与架构分类</div>
      </a>
      <a href="/zh/design-guide.html" style="display: block; padding: 0.75rem 1rem; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 4px; text-decoration: none; color: inherit;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #0B1D47;">步骤 1 · 构型</div>
        <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a;">1 识别锁型 →</div>
        <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">机械分类与排他红线识别</div>
      </a>
      <a href="/zh/dimension-reference.html" style="display: block; padding: 0.75rem 1rem; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 4px; text-decoration: none; color: inherit;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #0B1D47;">步骤 2 · 量测</div>
        <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a;">2 核对结构与尺寸 →</div>
        <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">安装包络与公差基准矩阵</div>
      </a>
      <a href="/zh/torque-current-estimate.html" style="display: block; padding: 0.75rem 1rem; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 4px; text-decoration: none; color: inherit;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #0B1D47;">步骤 3 · 动力</div>
        <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a;">3 计算驱动参数 →</div>
        <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">动力总成模型与电机推导</div>
      </a>
      <a href="/zh/state-sensing.html" style="display: block; padding: 0.75rem 1rem; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 4px; text-decoration: none; color: inherit;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #0B1D47;">步骤 4 · 传感</div>
        <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a;">4 设计传感与安装适配 →</div>
        <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">门框状态与传感器拓扑设计</div>
      </a>
      <a href="/zh/drive-protection.html" style="display: block; padding: 0.75rem 1rem; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 4px; text-decoration: none; color: inherit;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #0B1D47;">步骤 5 · 电路</div>
        <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a;">5 核查安全与合规 →</div>
        <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">H 桥锁存保护与逃生防火</div>
      </a>
      <a href="/zh/open-items.html" style="display: block; padding: 0.75rem 1rem; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 4px; text-decoration: none; color: inherit;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #0B1D47;">步骤 6 · 验证</div>
        <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a;">6 实测验证 →</div>
        <div style="font-size: 0.78rem; color: #64748b; margin-top: 2px;">实验室台架与待核清单闭环</div>
      </a>
    </div>
  </div>
</section>

<!-- 可视化板块 3: 站点索引树 (按实际目录结构与导航组织，移动端可折叠) -->
<section style="margin-bottom: 2rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.25rem;">
  <h2 style="margin: 0 0 0.5rem; font-size: 1.15rem; font-weight: 800; color: #0B1D47;">🌲 站点结构索引树 (按实际体系组织)</h2>
  <p style="margin: 0 0 1rem; font-size: 0.88rem; color: #475569;">汇集全站真实路由节点（在 360px 宽度下自适应呈现为结构化列表）：</p>

  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem;">
    <!-- 分支 1: 现场与排雷 -->
    <details open style="border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.75rem; background: #f8fafc;">
      <summary style="font-weight: 700; color: #0B1D47; cursor: pointer; margin-bottom: 0.5rem;">🛠️ 现场识别与排雷体系</summary>
      <ul style="margin: 0; padding-left: 1.25rem; font-size: 0.85rem; color: #334155; line-height: 1.8;">
        <li><a href="/zh/identify.html">现场门锁识别指南</a> (五问排查向导)</li>
        <li><span style="color: #64748b;">拍照识别直出</span> <span style="font-size: 0.7rem; background: #e2e8f0; padding: 1px 4px; border-radius: 3px;">规划中·未实现</span></li>
        <li><a href="/zh/measure.html">现场测量尺寸指南</a> (量规基准)</li>
        <li><a href="/zh/field-issues.html">避坑实录与现场实测</a> (偏心卡死与防裂)</li>
        <li><a href="/zh/japan-engravings.html">日本刻印速查字典</a> (MIWA / GOAL / SHOWA)</li>
      </ul>
    </details>

    <!-- 分支 2: 产品与研发 -->
    <details open style="border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.75rem; background: #f8fafc;">
      <summary style="font-weight: 700; color: #0B1D47; cursor: pointer; margin-bottom: 0.5rem;">📐 产品工程与设计规范</summary>
      <ul style="margin: 0; padding-left: 1.25rem; font-size: 0.85rem; color: #334155; line-height: 1.8;">
        <li><a href="/zh/design-guide.html">智能锁研发工程指南</a> (七步方法论)</li>
        <li><a href="/zh/dimension-reference.html">尺寸与公差基准矩阵</a> (包络与配合)</li>
        <li><a href="/zh/torque-current-estimate.html">扭矩与电流估算器</a> (动力学公式)</li>
        <li><a href="/zh/state-sensing.html">四维状态检测拓扑</a> (门位与锁舌)</li>
        <li><a href="/zh/drive-protection.html">驱动电路安全与合规</a> (H 桥保护)</li>
        <li><a href="/zh/open-items.html">工程验证缺口与待核清单</a> (测试闭环)</li>
      </ul>
    </details>

    <!-- 分支 3: 后装锁与方案 -->
    <details open style="border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.75rem; background: #f8fafc;">
      <summary style="font-weight: 700; color: #0B1D47; cursor: pointer; margin-bottom: 0.5rem;">⚡ 后装锁与标杆方案</summary>
      <ul style="margin: 0; padding-left: 1.25rem; font-size: 0.85rem; color: #334155; line-height: 1.8;">
        <li><a href="/zh/competitors.html">主流后装锁工程对比总览</a> (12 款横评)</li>
        <li><a href="/zh/competitors-brands.html">8 大标杆品牌代际演进</a></li>
        <li><a href="/zh/competitor-reviews.html">全球对比与文献索引</a> (15 篇文献)</li>
        <li><a href="/zh/patent-avoidance.html">公开专利规避设计参考</a> <span style="font-size: 0.7rem; color: #64748b;">(非法律意见)</span></li>
      </ul>
    </details>

    <!-- 分支 4: 全球数据库与标准 -->
    <details open style="border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.75rem; background: #f8fafc;">
      <summary style="font-weight: 700; color: #0B1D47; cursor: pointer; margin-bottom: 0.5rem;">🌐 全球锁具数据库与 8 大地理板块</summary>
      <ul style="margin: 0; padding-left: 1.25rem; font-size: 0.85rem; color: #334155; line-height: 1.8;">
        <li><a href="/zh/locks/index.html">全球锁型图库</a> (75 款实拍与工程剖面)</li>
        <li><a href="/zh/locks/table.html">锁族参数表格速查矩阵</a> (17 锁族)</li>
        <li><a href="/zh/standards/index.html">国际五金工程标准索引</a> (DIN/EN/ANSI)</li>
        <li><a href="/zh/extended-resources.html">非欧区域扩展资料库</a></li>
        <li style="margin-top: 4px; font-weight: 700; color: #0B1D47;">8 大工业地理板块细分入口：</li>
        <li style="font-size: 0.8rem; line-height: 1.6;">
          <a href="/zh/categories/europe5.html">🇪🇺 欧陆五国板块</a> · 
          <a href="/zh/categories/na.html">🇺🇸 北美标准板块</a> · 
          <a href="/zh/categories/uk-anz.html">🇦🇺🇬🇧 澳洲与英国板块</a> · 
          <a href="/zh/categories/sea.html">🇸🇬🇲🇾 东南亚板块</a> · 
          <a href="/zh/categories/latam.html">🌎 拉美新兴板块</a> · 
          <a href="/zh/categories/jp-kr.html">🇯🇵🇰🇷 日韩精工板块</a> · 
          <a href="/zh/categories/gcc.html">🇦🇪🇸🇦 中东海湾板块</a> · 
          <a href="/zh/categories/af-sa.html">🇮🇳🇿🇦 非洲与南亚板块</a>
        </li>
      </ul>
    </details>

    <!-- 分支 5: 数据与公共服务 -->
    <details open style="border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.75rem; background: #f8fafc;">
      <summary style="font-weight: 700; color: #0B1D47; cursor: pointer; margin-bottom: 0.5rem;">💾 数据中心与溯源体系</summary>
      <ul style="margin: 0; padding-left: 1.25rem; font-size: 0.85rem; color: #334155; line-height: 1.8;">
        <li><a href="/zh/data.html">数据中心与机读文件下载</a> (JSON/CSV)</li>
        <li><a href="/zh/sources-confidence.html">数据来源与可信度分级规范</a> (四档红线)</li>
        <li><a href="/zh/adapters.html">转接工具与配件 BOM 清单</a></li>
        <li><a href="/zh/search.html">全站工程检索中心</a></li>
      </ul>
    </details>
  </div>
</section>
