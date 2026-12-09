---
title: "全球门锁工程知识地图 (Engineering Knowledge Map)"
description: "提供分级树状图 (View A) 与实体交互拓扑关系图 (View B)，深度串联锁型识别、机械尺寸标准化、动力总成与制造装配全景。"
slug: "knowledge-map.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回工程师设计要点 (Design Guide)
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">KNOWLEDGE-MAP &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Architecture &middot; 知识拓扑与关系架构
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">全球门锁工程知识地图 (Engineering Knowledge Map)</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    以统一实体模型串联锁型识别、机械尺寸标准化、改装可行性、动力总成计算与制造工艺，清晰区分 Stage 1 当前聚焦能力与 Stage 2/3 规划分支。
  </p>
</div>

<div style="display: flex; gap: 12px; margin-bottom: 24px;">
  <a href="#tree-view" style="display: inline-block; padding: 8px 16px; background: #0284c7; color: #ffffff; border-radius: 6px; font-weight: 700; font-size: 0.88rem; text-decoration: none;">切换至 View A：分级树状视图 ↓</a>
  <a href="#relational-view" style="display: inline-block; padding: 8px 16px; background: #0f172a; color: #ffffff; border-radius: 6px; font-weight: 700; font-size: 0.88rem; text-decoration: none;">切换至 View B：实体关系图谱 ↓</a>
</div>


<!-- Interactive Search & Filter Component for Engineering Knowledge Map -->
<div class="knowledge-map-filter" style="margin: 20px 0; padding: 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px;">
  <div style="font-size: 0.92rem; font-weight: 700; color: #0b1d47; margin-bottom: 8px;">🔍 交互搜索与节点过滤</div>
  <div style="display: flex; gap: 10px; flex-wrap: wrap;">
    <input type="text" id="kmap-search-input" placeholder="输入节点关键词 (如: 锁族, 扭矩, 尾轴, Nuki)..." style="flex: 1; min-width: 240px; padding: 8px 12px; border: 1.5px solid #cbd5e1; border-radius: 6px; font-size: 0.88rem;" oninput="filterKnowledgeMap(this.value)">
    <button onclick="toggleAllBranches(true)" style="padding: 8px 14px; background: #0284c7; color: white; border: none; border-radius: 6px; font-weight: 700; font-size: 0.82rem; cursor: pointer;">全部展开</button>
    <button onclick="toggleAllBranches(false)" style="padding: 8px 14px; background: #64748b; color: white; border: none; border-radius: 6px; font-weight: 700; font-size: 0.82rem; cursor: pointer;">全部折叠</button>
  </div>
  <div id="kmap-search-status" style="margin-top: 8px; font-size: 0.78rem; color: #64748b;"></div>
</div>

<script>
function filterKnowledgeMap(query) {
  const q = query.trim().toLowerCase();
  const details = document.querySelectorAll('#tree-view details, #relational-view > div > div');
  let matched = 0;
  details.forEach(el => {
    const text = el.textContent.toLowerCase();
    if (!q || text.includes(q)) {
      el.style.display = '';
      if (q && el.tagName === 'DETAILS') el.open = true;
      matched++;
    } else {
      el.style.display = 'none';
    }
  });
  const status = document.getElementById('kmap-search-status');
  if (status) {
    status.textContent = q ? `匹配到 ${matched} 个相关知识节点` : '';
  }
}

function toggleAllBranches(open) {
  document.querySelectorAll('#tree-view details').forEach(d => {
    d.open = open;
  });
}
</script>

<h2 id="tree-view">View A：分级层次树视图 (Hierarchical Tree View)</h2>

<div style="background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 20px; margin-bottom: 32px;">
  <div style="font-weight: 800; font-size: 1.1rem; color: #0b1d47; margin-bottom: 16px; border-bottom: 2px solid #0284c7; padding-bottom: 8px;">
    GLOBAL LOCK KNOWLEDGE BASE · 全球机械门锁工程知识库
  </div>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">01</span>
      <strong>01. 锁型识别体系 (LOCK IDENTIFICATION)</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 当前核心]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>区域大区 (Region)：</strong>北美、欧洲五强、东南亚、英国与澳新、拉美、海湾 GCC、日韩、南非<br>
      &bull; <strong>锁族分类 (Lock Family)：</strong><a href="/zh/locks" style="color: #0284c7; font-weight: 600;">17 大锁族标准定义库 →</a><br>
      &bull; <strong>代表型号 (Lock Model)：</strong><a href="/zh/locks" style="color: #0284c7; font-weight: 600;">75 款全球主流门锁实态卡片 →</a><br>
      &bull; <strong>识别决策树 (Decision Tree)：</strong><a href="/zh/identify" style="color: #0284c7; font-weight: 600;">五步特征匹配识别问卷 →</a>
    </div>
  </details>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">02</span>
      <strong>02. 机械尺寸标准化 (DIMENSION STANDARDIZATION)</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 当前核心]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>背距 (Backset)：</strong>ANSI 60/70mm、DIN 55/65mm、MIWA 51/64mm<br>
      &bull; <strong>中心距 (PZ)：</strong>DIN 72/92mm、法国 70mm、意大利 85mm、英标 48.5/57mm<br>
      &bull; <strong>锁芯伸出量 (Cylinder A/B)：</strong>欧标凸出 3~5mm 夹持余量标准<br>
      &bull; <strong>全景量测手册：</strong><a href="/zh/measure" style="color: #0284c7; font-weight: 600;">尺寸公差与下沉量测算规范 →</a>
    </div>
  </details>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">03</span>
      <strong>03. 机械兼容性评定 (MECHANICAL COMPATIBILITY)</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 当前核心]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>机械传动接口：</strong>扁平尾轴 (Tailpiece)、偏心拨桃 (Cam)、大旋钮 (Thumbturn)<br>
      &bull; <strong>免打孔改装判断：</strong>租客无损背胶固定极限、底板机械胀紧螺栓支点<br>
      &bull; <strong>兼容评估指引：</strong><a href="/zh/design-guide" style="color: #0284c7; font-weight: 600;">改装避坑与力矩支点工程要点 →</a>
    </div>
  </details>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">04</span>
      <strong>04. 后装锁方案工程对标 (COMPETITOR ENGINEERING)</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 当前核心]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>收录标杆产品：</strong><a href="/zh/competitors" style="color: #0284c7; font-weight: 600;">8 大主流品牌共 12 款标杆详细拆解清单 →</a><br>
      &bull; <strong>代际演进与架构取舍：</strong>夹钥匙方案 vs 专用模块化锁芯 vs 隐藏式死栓
    </div>
  </details>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">05</span>
      <strong>05. 电机动力与扭矩核算 (MOTOR &amp; POWERTRAIN)</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 当前核心]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>动力全景三表：</strong><a href="/zh/torque-current-estimate" style="color: #0284c7; font-weight: 600;">表 A 门锁需求、表 B 后装锁标称、表 C 余量匹配对照 →</a><br>
      &bull; <strong>工况与电机选型：</strong>额定工作扭矩、峰值堵转扭矩、减速比与供电峰值电流推算
    </div>
  </details>

  <!-- Future Stages 2 & 3: Visually Muted but WCAG AA Compliant -->
  <div style="margin-top: 20px; border-top: 1px dashed #cbd5e1; padding-top: 16px;">
    <div style="font-size: 0.85rem; font-weight: 700; color: #64748b; margin-bottom: 10px;">
      未来演进与远期愿景体系 (Stage 2 &amp; Stage 3 · 规划中)
    </div>

    <details style="margin-bottom: 8px; opacity: 0.88;">
      <summary style="font-size: 0.88rem; color: #475569; cursor: pointer;">
        <span style="color: #94a3b8; margin-right: 6px;">06</span>
        06. 门位状态感知架构 (STATE SENSING) <span style="font-size: 0.70rem; color: #64748b; background: #f1f5f9; padding: 1px 6px; border-radius: 4px;">[Stage 2 规划中]</span>
      </summary>
      <div style="padding-left: 28px; font-size: 0.82rem; color: #64748b; margin-top: 4px;">
        TMR 纳安级磁阻、门框扣板行程机械触点、微瓦功耗预算模型。
      </div>
    </details>

    <details style="margin-bottom: 8px; opacity: 0.88;">
      <summary style="font-size: 0.88rem; color: #475569; cursor: pointer;">
        <span style="color: #94a3b8; margin-right: 6px;">07</span>
        07. 驱动保护与安全合规 (SAFETY &amp; COMPLIANCE) <span style="font-size: 0.70rem; color: #64748b; background: #f1f5f9; padding: 1px 6px; border-radius: 4px;">[Stage 2 规划中]</span>
      </summary>
      <div style="padding-left: 28px; font-size: 0.82rem; color: #64748b; margin-top: 4px;">
        防夹电流检测阈值、紧急机械离合机构、逃生通道合规规范。
      </div>
    </details>

    <details style="margin-bottom: 8px; opacity: 0.88;">
      <summary style="font-size: 0.88rem; color: #475569; cursor: pointer;">
        <span style="color: #94a3b8; margin-right: 6px;">08</span>
        08. 转接件与生产制造 (ADAPTER &amp; MANUFACTURING) <span style="font-size: 0.70rem; color: #64748b; background: #f1f5f9; padding: 1px 6px; border-radius: 4px;">[Stage 2 规划中]</span>
      </summary>
      <div style="padding-left: 28px; font-size: 0.82rem; color: #64748b; margin-top: 4px;">
        <a href="/zh/adapters" style="color: #64748b; text-decoration: underline;">12 款硬件转接件 BOM 清单</a>、注塑/CNC 制造工艺、公差配合。
      </div>
    </details>

    <details style="margin-bottom: 8px; opacity: 0.88;">
      <summary style="font-size: 0.88rem; color: #475569; cursor: pointer;">
        <span style="color: #94a3b8; margin-right: 6px;">09</span>
        09. 工程验证与证据链 (TEST &amp; EVIDENCE) <span style="font-size: 0.70rem; color: #64748b; background: #f1f5f9; padding: 1px 6px; border-radius: 4px;">[Stage 2 规划中]</span>
      </summary>
      <div style="padding-left: 28px; font-size: 0.82rem; color: #64748b; margin-top: 4px;">
        台架拉压试验台、疲劳回转寿命测试、四级来源证据核销台账。
      </div>
    </details>
  </div>
</div>

<h2 id="relational-view">View B：实体关系网络图谱 (Relational Map View)</h2>

<div style="background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 20px; margin-bottom: 32px;">
  <p style="font-size: 0.88rem; color: #475569; margin-top: 0;">
    本图谱展示实体层级关系与核心设计链路。节点之间基于真实数据外键关联，未入库或未验证的关系标注为待核。
  </p>

  <div style="display: flex; flex-direction: column; gap: 16px;">
    <!-- Pipeline 1 -->
    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0284c7; padding: 12px 16px; border-radius: 6px;">
      <div style="font-size: 0.78rem; font-weight: 700; color: #0284c7; text-transform: uppercase;">核心设计链路 1 · 识别与尺寸标准化</div>
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin: 4px 0;">
        REGION (大区) &rarr; LOCK FAMILY (锁族) &rarr; LOCK MODEL (锁型卡片) &rarr; MEASUREMENTS (公差尺寸) &rarr; COMPATIBILITY ASSESSMENT (兼容评定)
      </div>
      <div style="font-size: 0.82rem; color: #64748b;">
        贯通 8 大板块、17 锁族、75 款门锁卡片，评定是否支持免打孔改装。
      </div>
    </div>

    <!-- Pipeline 2 -->
    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #10b981; padding: 12px 16px; border-radius: 6px;">
      <div style="font-size: 0.78rem; font-weight: 700; color: #059669; text-transform: uppercase;">核心设计链路 2 · 动力匹配与电机选型</div>
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin: 4px 0;">
        LOCK MODEL (锁型) &rarr; LOAD RESISTANCE (阻力需求) &rarr; REQUIRED TORQUE (目标扭矩) &rarr; MOTOR (电机选型) &rarr; GEARBOX (减速比)
      </div>
      <div style="font-size: 0.82rem; color: #64748b;">
        依据表 A 门锁侧 0.4~2.5 N·m 阻力，计算理论驱动扭矩与峰值电流。
      </div>
    </div>

    <!-- Pipeline 3 -->
    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #f59e0b; padding: 12px 16px; border-radius: 6px;">
      <div style="font-size: 0.78rem; font-weight: 700; color: #d97706; text-transform: uppercase;">核心设计链路 3 · 制造装配与 BOM</div>
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin: 4px 0;">
        LOCK MODEL (锁型) &rarr; MECHANICAL INTERFACE (物理接口) &rarr; ADAPTER (转接件) &rarr; MATERIAL (材质/工艺) &rarr; BOM (物料清单)
      </div>
      <div style="font-size: 0.82rem; color: #64748b;">
        覆盖 12 款机械转接件（夹钥匙、尾轴套、拨叉转接），配套注塑/CNC 工艺评估。
      </div>
    </div>

    <!-- Pipeline 4 -->
    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #8b5cf6; padding: 12px 16px; border-radius: 6px;">
      <div style="font-size: 0.78rem; font-weight: 700; color: #7c3aed; text-transform: uppercase;">核心设计链路 4 · 后装锁对标与架构借鉴</div>
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin: 4px 0;">
        COMPETITOR BRAND (品牌) &rarr; PRODUCT (产品型号) &rarr; GENERATION (代际) &rarr; ARCHITECTURE (机械结构) &rarr; SPECIFICATIONS (标称参数)
      </div>
      <div style="font-size: 0.82rem; color: #64748b;">
        对标 8 品牌 12 款标杆，涵盖行星齿轮、超短轴直驱、双电机与翼扣背板。
      </div>
    </div>
  </div>
</div>
