---
title: 全球机械门锁识别、后装兼容性分析与智能锁工程设计平台
description: 面向智能门锁硬件工程师、产品决策者与专业安装人员的开放工程知识库：收录全球 8 大工业板块真实机械锁具、关键几何包络与公差基准、动力总成力学模型与 7 步后装工程闭环。
---

<!-- ==========================================
     01 首屏板块：简短定位 + 搜索框前置 + 三大角色入口 (任务语言)
     ========================================== -->
<header class="home-hero-header">
  <h1 class="home-hero-title">全球机械门锁识别、后装兼容性分析与智能锁工程设计平台</h1>
  <p class="home-hero-desc" style="font-size: 1rem; color: #475569; margin: 0.5rem 0 1.25rem; line-height: 1.6;">
    面向门锁现场核实、智能锁后装研发与五金行业研究的中立工程技术参考资料库。
  </p>
</header>

<!-- 前置全站搜索框 -->
<div class="home-search-bar" role="search" style="margin-top: 1rem; margin-bottom: 2rem;">
  <form action="/zh/search.html" method="get" class="search-form">
    <input type="search" name="q" class="search-input" placeholder="输入锁族代号、标准号、品牌或地区（如 Euro Profile、DIN 18251、Schlage、海湾等）" aria-label="搜索锁族代号、标准号、品牌或地区" />
    <button type="submit" class="btn btn-primary search-btn">全站搜索</button>
  </form>
  <p class="search-bar-disclaimer">说明：无脚本时表单通过 GET 提交跳转至搜索页，页面检索与结果展现由搜索页脚本执行。</p>
</div>

<!-- 三大入口区 (任务语言) -->
<section class="home-section" id="portals" aria-label="三类任务入口">
  <div class="task-card-grid">
    <!-- Card 1: 现场 · 我眼前的这把锁 -->
    <div class="ui-card task-card" style="display: flex; flex-direction: column; overflow: hidden; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff;">
      <div class="task-card-media" style="width: 100%; height: 220px; overflow: hidden; background: #f1f5f9;">
        <!-- FIELD_IMAGE_FREEZE: 用户指定保留实拍参考图，授权未核实，禁止自动删除或重写为原创/CC BY 4.0；历史依据: commit 03390bc784251a0dea123360f518cdf27ad89292 (assets/images/entry/entry-field-v2.webp) -->
        <picture>
          <source srcset="/assets/images/entry/entry-field-v2.webp" type="image/webp">
          <img src="/assets/images/entry/entry-field-v2.jpg" alt="操作者双手持手机横屏近距离拍摄门锁锁舌侧面核验兼容性与尺寸" loading="lazy" style="width: 100%; height: 100%; object-fit: cover; display: block;" width="800" height="549">
        </picture>
      </div>
      <div style="padding: 1.25rem; display: flex; flex-direction: column; flex: 1;">
        <div class="task-card-header">
          <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
          <h2 class="task-card-title" style="font-size: 1.15rem; font-weight: 800; color: #0B1D47; margin: 0 0 0.5rem; line-height: 1.35;">现场 · 我眼前的这把锁</h2>
        </div>
        <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
        <p style="font-size: 0.88rem; color: #334155; margin: 0 0 0.75rem; line-height: 1.5;">识别门锁、测量尺寸、判断能否安装后装智能锁。</p>
        <div style="margin-bottom: 1rem;">
          <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
          <span class="badge-planned" style="display: inline-block; font-size: 0.75rem; font-weight: 600; padding: 2px 6px; border-radius: 4px; background: #fef9c3; color: #854d0e; border: 1px solid #fef08a;">规划中·未实现</span>
          <span style="font-size: 0.78rem; color: #64748b; margin-left: 4px;">手机拍照识别规划中，当前提供五问特征排查向导</span>
        </div>
        <div style="margin-top: auto;">
          <a href="/zh/identify.html" class="btn btn-primary" style="display: inline-block; width: 100%; text-align: center; text-decoration: none;" target="_self">识别我的门锁 →</a>
        </div>
      </div>
    </div>

    <!-- Card 2: 产品 · 我要设计或开发一款锁 -->
    <div class="ui-card task-card" style="display: flex; flex-direction: column; overflow: hidden; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff;">
      <div class="task-card-media" style="width: 100%; height: 220px; overflow: hidden; background: #0f172a;">
        <img src="/assets/images/diagrams/entry-product-schematic.svg" alt="欧标锁芯与嵌入式锁体装配配合原创结构示意图：包含传动凸轮、方榫与锁舌传动" loading="lazy" style="width: 100%; height: 100%; object-fit: contain; display: block;" width="800" height="500">
      </div>
      <div style="padding: 1.25rem; display: flex; flex-direction: column; flex: 1;">
        <div class="task-card-header">
          <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
          <h2 class="task-card-title" style="font-size: 1.15rem; font-weight: 800; color: #0B1D47; margin: 0 0 0.5rem; line-height: 1.35;">产品 · 我要设计或开发一款锁</h2>
        </div>
        <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
        <p style="font-size: 0.88rem; color: #334155; margin: 0 0 1.25rem; line-height: 1.5;">研究机械结构、竞品、传动方案、尺寸与公差。</p>
        <div style="margin-top: auto;">
          <a href="/zh/design-guide.html" class="btn btn-primary" style="display: inline-block; width: 100%; text-align: center; text-decoration: none;" target="_self">开始智能锁研发 →</a>
        </div>
      </div>
    </div>

    <!-- Card 3: 行业 · 全行业探索者 -->
    <div class="ui-card task-card" style="display: flex; flex-direction: column; overflow: hidden; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff;">
      <div class="task-card-media" style="width: 100%; height: 220px; overflow: hidden; background: #0b1120;">
        <img src="/assets/images/diagrams/entry-industry-schematic.svg" alt="全球主流机械锁具核心构型图谱原创结构示意图：包含插芯锁体、美标死锁、外装夜闩与锁芯" loading="lazy" style="width: 100%; height: 100%; object-fit: contain; display: block;" width="800" height="500">
      </div>
      <div style="padding: 1.25rem; display: flex; flex-direction: column; flex: 1;">
        <div class="task-card-header">
          <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
          <h2 class="task-card-title" style="font-size: 1.15rem; font-weight: 800; color: #0B1D47; margin: 0 0 0.5rem; line-height: 1.35;">行业 · 全行业探索者</h2>
        </div>
        <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
        <p style="font-size: 0.88rem; color: #334155; margin: 0 0 1.25rem; line-height: 1.5;">探索全球锁具、品牌、技术、市场与产业链。</p>
        <div style="margin-top: auto;">
          <a href="/zh/locks/index.html" class="btn btn-primary" style="display: inline-block; width: 100%; text-align: center; text-decoration: none;" target="_self">探索全球锁具数据库 →</a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ==========================================
     02 核心工程能力板块：我家的门锁, 适合安装哪款智能锁? (围绕四个用户问题)
     ========================================== -->
<section class="home-section" id="core-capabilities" aria-label="核心工程能力流程">
  <div class="home-eng-start-card" style="background: #ffffff;">
    <div class="home-eng-start-header" style="margin-bottom: 1rem;">
      <span class="home-eng-start-badge" style="font-size: 0.75rem; font-weight: 700; color: #475569; background: #f1f5f9; padding: 2px 8px; border-radius: 4px; display: inline-block; margin-bottom: 0.35rem;">核心工程能力</span>
      <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
      <h2 class="home-eng-start-title" style="font-size: 1.35rem; font-weight: 800; color: #0B1D47; margin: 0 0 0.35rem; line-height: 1.35;">我家的门锁，适合安装哪款智能锁？</h2>
      <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
      <p style="font-size: 0.92rem; color: #334155; margin: 0 0 0.35rem; line-height: 1.55;">从认识现有门锁开始，了解机械结构、测量关键尺寸，判断后装智能锁的适配条件。</p>
      <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
      <p style="font-size: 0.8rem; color: #64748b; margin: 0 0 1rem; line-height: 1.45;">本站按锁型、尺寸与公差条件判断适配类别，不推荐具体品牌型号。</p>
    </div>

    <!-- 四个用户问题对照卡 -->
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 0.85rem; margin-bottom: 1.25rem;">
      <div style="padding: 0.85rem 1rem; border: 1px solid #e2e8f0; border-radius: 6px; background: #f8fafc;">
        <div style="font-size: 0.75rem; font-weight: 700; color: #1d4ed8; margin-bottom: 0.2rem;">问题 1</div>
        <div style="font-weight: 700; font-size: 0.88rem; color: #0B1D47; margin-bottom: 0.25rem;">我家的门锁是什么类型？</div>
        <div style="font-size: 0.78rem; color: #64748b; line-height: 1.45;">通过五问特征排查锁定欧标插芯、美标死锁、外装夜闩或特殊锁型（单张照片还不能可靠判断锁型）。</div>
      </div>
      <div style="padding: 0.85rem 1rem; border: 1px solid #e2e8f0; border-radius: 6px; background: #f8fafc;">
        <div style="font-size: 0.75rem; font-weight: 700; color: #1d4ed8; margin-bottom: 0.2rem;">问题 2</div>
        <div style="font-weight: 700; font-size: 0.88rem; color: #0B1D47; margin-bottom: 0.25rem;">需要测量哪些关键尺寸？</div>
        <div style="font-size: 0.78rem; color: #64748b; line-height: 1.45;">卡尺实测锁芯内外半长、背距、中心距(PZ)、门厚与扣板口袋避空深度。</div>
      </div>
      <div style="padding: 0.85rem 1rem; border: 1px solid #e2e8f0; border-radius: 6px; background: #f8fafc;">
        <div style="font-size: 0.75rem; font-weight: 700; color: #1d4ed8; margin-bottom: 0.2rem;">问题 3</div>
        <div style="font-weight: 700; font-size: 0.88rem; color: #0B1D47; margin-bottom: 0.25rem;">能否安装后装智能锁？</div>
        <div style="font-size: 0.78rem; color: #64748b; line-height: 1.45;">对照锁芯突出量、双离合/应急功能要求及旋钮形态评估夹持可行性。</div>
      </div>
      <div style="padding: 0.85rem 1rem; border: 1px solid #e2e8f0; border-radius: 6px; background: #f8fafc;">
        <div style="font-size: 0.75rem; font-weight: 700; color: #1d4ed8; margin-bottom: 0.2rem;">问题 4</div>
        <div style="font-weight: 700; font-size: 0.88rem; color: #0B1D47; margin-bottom: 0.25rem;">有哪些机械结构、公差和安装风险？</div>
        <div style="font-size: 0.78rem; color: #64748b; line-height: 1.45;">门扇沉降偏心卡阻、天地杆阻尼过大、电机堵转与机械逃生失效排查。</div>
      </div>
    </div>

    <!-- 流程图式五步链条 -->
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 0.75rem; align-items: stretch;">
      <div style="padding: 0.85rem 0.5rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #f8fafc; text-align: center;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #2563eb; margin-bottom: 0.25rem;">STEP 1 · 识别</div>
        <div style="font-weight: 700; font-size: 0.88rem; color: #0B1D47; margin-bottom: 0.2rem;">五问机械特征排查</div>
        <!-- FROZEN_COPY: user-mandated text, do not change in later rounds -->
        <div style="font-size: 0.72rem; color: #b45309; font-weight: 600;">(手机拍照识别规划中·未实现)</div>
      </div>
      <div style="padding: 0.85rem 0.5rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #f8fafc; text-align: center;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #2563eb; margin-bottom: 0.25rem;">STEP 2 · 构型</div>
        <div style="font-weight: 700; font-size: 0.88rem; color: #0B1D47; margin-bottom: 0.2rem;">标准锁族定位</div>
        <div style="font-size: 0.72rem; color: #64748b;">匹配标准化锁体</div>
      </div>
      <div style="padding: 0.85rem 0.5rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #f8fafc; text-align: center;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #2563eb; margin-bottom: 0.25rem;">STEP 3 · 测量</div>
        <div style="font-weight: 700; font-size: 0.88rem; color: #0B1D47; margin-bottom: 0.2rem;">量规卡尺实测</div>
        <div style="font-size: 0.72rem; color: #64748b;">工规量具核实 5 参数</div>
      </div>
      <div style="padding: 0.85rem 0.5rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #f8fafc; text-align: center;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #2563eb; margin-bottom: 0.25rem;">STEP 4 · 公差</div>
        <div style="font-weight: 700; font-size: 0.88rem; color: #0B1D47; margin-bottom: 0.2rem;">公差配合核验</div>
        <div style="font-size: 0.72rem; color: #64748b;">吸纳门扇形变余量</div>
      </div>
      <div style="padding: 0.85rem 0.5rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #f8fafc; text-align: center;">
        <div style="font-size: 0.72rem; font-weight: 800; color: #2563eb; margin-bottom: 0.25rem;">STEP 5 · 兼容性</div>
        <div style="font-weight: 700; font-size: 0.88rem; color: #0B1D47; margin-bottom: 0.2rem;">兼容性综合判定</div>
        <div style="font-size: 0.72rem; color: #64748b;">(须实测确认，无自动保证)</div>
      </div>
    </div>
  </div>
</section>

<!-- ==========================================
     03 产品研发板块：七步后装研发闭环流程
     ========================================== -->
<section class="home-section" id="engineering-start" aria-label="工程起步七步研发流程">
  <div class="home-eng-start-card">
    <div class="home-eng-start-header">
      <h2 class="home-eng-start-title">智能锁研发流程：7 步后装工程闭环</h2>
      <p style="font-size: 0.88rem; color: #475569; margin: 0.25rem 0 0;">全站研发路径唯一完整展示：覆盖从市售竞品调研、标准核实、动力计算到现场开孔测试闭环：</p>
    </div>

    <div class="home-nav-strip-wrap" style="margin-top: 1rem;">
      <div class="home-nav-strip-label-row">
        <span class="home-nav-strip-label">🗺️ 研发路径完整节点：</span>
        <a href="/zh/site-map.html" target="_self" class="home-nav-strip-maplink">查看全站地图 →</a>
      </div>
      <div class="home-nav-strip-steps">
        <a href="/zh/competitors.html" target="_self" class="home-step-btn">0 看后装锁</a>
        <span class="home-step-arrow">→</span>
        <a href="/zh/identify.html" target="_self" class="home-step-btn">1 认锁</a>
        <span class="home-step-arrow">→</span>
        <a href="/zh/dimension-reference.html" target="_self" class="home-step-btn">2 查尺寸</a>
        <span class="home-step-arrow">→</span>
        <a href="/zh/torque-current-estimate.html" target="_self" class="home-step-btn">3 算扭矩与电流</a>
        <span class="home-step-arrow">→</span>
        <a href="/zh/state-sensing.html" target="_self" class="home-step-btn">4 配传感与门框</a>
        <span class="home-step-arrow">→</span>
        <a href="/zh/drive-protection.html" target="_self" class="home-step-btn">5 保安全与合规</a>
        <span class="home-step-arrow">→</span>
        <a href="/zh/open-items.html" target="_self" class="home-step-btn">6 做验证与测试</a>
      </div>
    </div>
  </div>
</section>

<!-- ==========================================
     04 全球覆盖板块：宏观三指标 + 8 大地理板块概览
     ========================================== -->
<section class="home-section" id="catalog" aria-label="全球机械锁数据库总览">
  <div style="display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 1.25rem;">
    <div>
      <h2 class="home-section-title" style="margin-bottom: 0.25rem;">全球机械门锁数据库</h2>
      <p class="home-section-desc" style="margin: 0;">收录全球主流工业板块标准锁族数据，详情直接进入对应板块查阅：</p>
    </div>
    <a class="btn btn-secondary" href="/zh/locks/" style="text-decoration: none;" target="_self">进入全球数据库总表 →</a>
  </div>

  <!-- 三项宏观指标 (依据站内已有口径) -->
  <div class="archive-overview-banner" style="margin-bottom: 1.5rem;">
    <div class="archive-metric-card">
      <div class="archive-metric-num">8</div>
      <div class="archive-metric-label">地理板块</div>
      <div class="archive-metric-scope">涵盖欧陆、北美、澳英、东南亚、拉美、日韩、海湾、非南亚</div>
    </div>
    <div class="archive-metric-card">
      <div class="archive-metric-num">17</div>
      <div class="archive-metric-label">已收录锁族</div>
      <div class="archive-metric-scope">对应 catalog 独立标准锁族数据定义文件，涵盖 16 个门锁族与 1 个挂锁搭扣族</div>
    </div>
    <div class="archive-metric-card">
      <div class="archive-metric-num">75</div>
      <div class="archive-metric-label">锁型图库记录</div>
      <div class="archive-metric-scope">对应 gallery 实拍门态与工程剖面样本总和（部分历史样本待进一步实物交叉复核）</div>
    </div>
  </div>

  <!-- 八个地区紧凑入口网格 -->
  <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 1rem;">
    <a href="/zh/categories/europe5.html" target="_self" style="display: block; padding: 1rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #ffffff; text-decoration: none;">
      <div style="font-weight: 700; color: #0B1D47; margin-bottom: 0.25rem;">🇪🇺 欧陆五国板块</div>
      <div style="font-size: 0.8rem; color: #64748b;">收录 16 款 · 基准: DIN 18251 欧标插芯锁</div>
    </a>
    <a href="/zh/categories/na.html" target="_self" style="display: block; padding: 1rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #ffffff; text-decoration: none;">
      <div style="font-weight: 700; color: #0B1D47; margin-bottom: 0.25rem;">🇺🇸 北美标准板块</div>
      <div style="font-size: 0.8rem; color: #64748b;">收录 14 款 · 基准: 美标单缸插销死锁 (Schlage B60)</div>
    </a>
    <a href="/zh/categories/uk-anz.html" target="_self" style="display: block; padding: 1rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #ffffff; text-decoration: none;">
      <div style="font-weight: 700; color: #0B1D47; margin-bottom: 0.25rem;">🇦🇺🇬🇧 澳洲与英国板块</div>
      <div style="font-size: 0.8rem; color: #64748b;">收录 16 款 · 基准: 澳式外装双扣死锁 (Lockwood 001)</div>
    </a>
    <a href="/zh/categories/sea.html" target="_self" style="display: block; padding: 1rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #ffffff; text-decoration: none;">
      <div style="font-weight: 700; color: #0B1D47; margin-bottom: 0.25rem;">🇸🇬🇲🇾 东南亚板块</div>
      <div style="font-size: 0.8rem; color: #64748b;">收录 14 款 · 基准: 新加坡 HDB 铁闸双门联动锁</div>
    </a>
    <a href="/zh/categories/latam.html" target="_self" style="display: block; padding: 1rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #ffffff; text-decoration: none;">
      <div style="font-weight: 700; color: #0B1D47; margin-bottom: 0.25rem;">🌎 拉美新兴板块</div>
      <div style="font-size: 0.8rem; color: #64748b;">收录 10 款 · 基准: 巴西 ABNT 极窄背距插芯锁 (PADO)</div>
    </a>
    <a href="/zh/categories/jp-kr.html" target="_self" style="display: block; padding: 1rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #ffffff; text-decoration: none;">
      <div style="font-weight: 700; color: #0B1D47; margin-bottom: 0.25rem;">🇯🇵🇰🇷 日韩精工板块 <span style="font-size: 0.72rem; background: #fef3c7; color: #92400e; padding: 1px 5px; border-radius: 3px;">资料待补</span></div>
      <div style="font-size: 0.8rem; color: #64748b;">收录 1 款 · 基准: 日本 MIWA 13LA / B5 执手锁</div>
    </a>
    <a href="/zh/categories/gcc.html" target="_self" style="display: block; padding: 1rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #ffffff; text-decoration: none;">
      <div style="font-weight: 700; color: #0B1D47; margin-bottom: 0.25rem;">🇦🇪🇸🇦 中东海湾板块 <span style="font-size: 0.72rem; background: #fef3c7; color: #92400e; padding: 1px 5px; border-radius: 3px;">资料待补</span></div>
      <div style="font-size: 0.8rem; color: #64748b;">收录 2 款 · 基准: 海湾厚木门英标 85mm 重型插芯锁</div>
    </a>
    <a href="/zh/categories/af-sa.html" target="_self" style="display: block; padding: 1rem; border: 1px solid #cbd5e1; border-radius: 6px; background: #ffffff; text-decoration: none;">
      <div style="font-weight: 700; color: #0B1D47; margin-bottom: 0.25rem;">🇮🇳🇿🇦 非洲与南亚板块 <span style="font-size: 0.72rem; background: #fef3c7; color: #92400e; padding: 1px 5px; border-radius: 3px;">资料待补</span></div>
      <div style="font-size: 0.8rem; color: #64748b;">收录 2 款 · 基准: 印度 Godrej 三插销外装防撬死锁</div>
    </a>
  </div>
</section>

<!-- ==========================================
     05 工程资源板块：精选辅助资源与实录
     ========================================== -->
<section class="home-section" id="engineering-resources" aria-label="核心辅助工程资源">
  <div class="home-eng-start-card" style="background: #f8fafc;">
    <div class="home-eng-start-header">
      <h2 class="home-eng-start-title" style="font-size: 1.25rem;">精选工程资源与实录</h2>
      <p style="font-size: 0.88rem; color: #475569; margin: 0.25rem 0 0;">精选对后装智能锁研发与安装最具指导价值的实测基准与实录：</p>
    </div>

    <div class="home-resources-grid" style="margin-top: 1rem;">
      <div class="home-resource-item">
        <h3 class="home-resource-item-title"><a href="/zh/measure.html" target="_self">精准量测指南 →</a></h3>
        <p class="home-resource-item-desc">卡尺实测锁芯内外半长、方轴、背距与扣盒避空深度公差。</p>
      </div>
      <div class="home-resource-item">
        <h3 class="home-resource-item-title"><a href="/zh/field-issues.html" target="_self">避坑实录与现场问题 →</a></h3>
        <p class="home-resource-item-desc">门框下垂卡阻、偏心咬死、天地杆阻力与扩孔防裂排查实录。</p>
      </div>
      <div class="home-resource-item">
        <h3 class="home-resource-item-title"><a href="/zh/adapters.html" target="_self">转接件与结构配件 →</a></h3>
        <p class="home-resource-item-desc">拨片、转接轴套、垫片与安装固定结构 BOM 清单参考。</p>
      </div>
      <div class="home-resource-item">
        <h3 class="home-resource-item-title"><a href="/zh/standards/" target="_self">锁具标准索引总览 →</a></h3>
        <p class="home-resource-item-desc">DIN 18251/18252、EN 12209/1303 与 ANSI/BHMA 标准索引对照。</p>
      </div>
    </div>
  </div>
</section>
