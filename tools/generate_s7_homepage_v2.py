import re
import json

def generate_index_markdown(lang):
    is_zh = lang == "zh"
    
    # 2. Main Hero Section
    h1 = "全球机械门锁识别、后装兼容性分析与智能锁工程设计平台" if is_zh else "Global Mechanical Lock Identification, Retrofit Compatibility & Smart Lock Engineering Platform"
    subtitle = "面向智能门锁硬件工程师、产品决策者与专业安装人员的开放工程知识库：收录全球 8 大工业板块真实机械锁具、关键几何包络与公差基准、动力总成力学模型与 7 步后装工程闭环。" if is_zh else "Open engineering platform for smart lock hardware engineers, product leaders, and locksmiths: documenting 8 global industrial divisions, mechanical tolerances, powertrain sizing, and a 7-step retrofit engineering lifecycle."
    
    if is_zh:
        task_chain = """<div class="hero-task-chain" aria-label="核心工程任务链">
  <a class="task-chain-node" href="/zh/identify">识别门锁</a>
  <span class="task-chain-arrow">→</span>
  <a class="task-chain-node" href="/zh/measure">获取可靠尺寸与结构数据</a>
  <span class="task-chain-arrow">→</span>
  <a class="task-chain-node" href="/zh/engineering-matrices">判断后装可行性</a>
  <span class="task-chain-arrow">→</span>
  <a class="task-chain-node" href="/zh/design-guide">选择机械架构与驱动方案</a>
  <span class="task-chain-arrow">→</span>
  <a class="task-chain-node" href="/zh/open-items">完成设计、测试与验证</a>
</div>"""
    else:
        task_chain = """<div class="hero-task-chain" aria-label="Core Engineering Task Chain">
  <a class="task-chain-node" href="/en/identify">Identify Lock</a>
  <span class="task-chain-arrow">→</span>
  <a class="task-chain-node" href="/en/measure">Extract Dimensions &amp; Specs</a>
  <span class="task-chain-arrow">→</span>
  <a class="task-chain-node" href="/en/engineering-matrices">Assess Feasibility</a>
  <span class="task-chain-arrow">→</span>
  <a class="task-chain-node" href="/en/design-guide">Select Architecture &amp; Powertrain</a>
  <span class="task-chain-arrow">→</span>
  <a class="task-chain-node" href="/en/open-items">Design, Test &amp; Validate</a>
</div>"""

    # 3. Three Task Entries
    task_portal_title = "你来 GlobalLockSummary 想完成什么任务？" if is_zh else "What do you want to accomplish at GlobalLockSummary?"
    task_portal_desc = "三大专业路径并列互通，无排他门槛，直达现场工程实态与核心数据：" if is_zh else "Three parallel professional workflows with direct access to hardware data and specs:"
    
    if is_zh:
        tasks_html = f"""<section class="home-section" aria-label="{task_portal_title}">
  <h2 class="home-section-title">{task_portal_title}</h2>
  <p class="home-section-desc">{task_portal_desc}</p>
  <div class="task-card-grid">
    <div class="ui-card task-card">
      <div class="task-card-header">
        <span class="task-card-tag">01 · 门锁识别与安装人员 (Installer / Locksmith / Field Technician)</span>
        <h3 class="task-card-title">识别门锁并检查兼容性</h3>
        <p class="task-card-path"><strong>执行路径：</strong><a href="/zh/identify">识别</a> → <a href="/zh/locks">锁型库</a> → <a href="/zh/measure">测量</a> → <a href="/zh/engineering-matrices">兼容性判断</a></p>
      </div>
      <a class="btn btn-primary" href="/zh/identify">识别门锁并检查兼容性 →</a>
    </div>

    <div class="ui-card task-card">
      <div class="task-card-header">
        <span class="task-card-tag">02 · 智能锁产品与机械工程师 (Product Manager / Mechanical Engineer / R&D)</span>
        <h3 class="task-card-title">研究与设计</h3>
        <p class="task-card-path"><strong>执行路径：</strong><a href="/zh/competitors">竞品</a> → <a href="/zh/design-guide">机械架构</a> → <a href="/zh/torque-current-estimate">扭矩与电机</a> → <a href="/zh/adapters">转接</a> → <a href="/zh/field-issues">测试</a></p>
      </div>
      <a class="btn btn-primary" href="/zh/design-guide">研究与设计 →</a>
    </div>

    <div class="ui-card task-card">
      <div class="task-card-header">
        <span class="task-card-tag">03 · 技术研究与产品决策人员 (Researcher / Product Strategist / Sourcing)</span>
        <h3 class="task-card-title">探索与对比</h3>
        <p class="task-card-path"><strong>执行路径：</strong><a href="/zh/locks">锁型库</a> → <a href="/zh/competitors">竞品对比</a> → <a href="/zh/competitors-timeline">技术演进</a> → <a href="/zh/standards">标准</a> → <a href="/zh/data">数据中心</a></p>
      </div>
      <a class="btn btn-primary" href="/zh/data">探索与对比 →</a>
    </div>
  </div>
</section>"""
    else:
        tasks_html = f"""<section class="home-section" aria-label="{task_portal_title}">
  <h2 class="home-section-title">{task_portal_title}</h2>
  <p class="home-section-desc">{task_portal_desc}</p>
  <div class="task-card-grid">
    <div class="ui-card task-card">
      <div class="task-card-header">
        <span class="task-card-tag">01 · Installer / Locksmith / Field Technician</span>
        <h3 class="task-card-title">Identify lock and verify compatibility</h3>
        <p class="task-card-path"><strong>Path:</strong> <a href="/en/identify">Identify</a> → <a href="/en/locks">Catalog</a> → <a href="/en/measure">Measure</a> → <a href="/en/engineering-matrices">Compatibility</a></p>
      </div>
      <a class="btn btn-primary" href="/en/identify">Identify Lock &amp; Check Compatibility →</a>
    </div>

    <div class="ui-card task-card">
      <div class="task-card-header">
        <span class="task-card-tag">02 · Product Manager / Mechanical Engineer / R&D</span>
        <h3 class="task-card-title">Research and design</h3>
        <p class="task-card-path"><strong>Path:</strong> <a href="/en/competitors">Competitors</a> → <a href="/en/design-guide">Architecture</a> → <a href="/en/torque-current-estimate">Torque &amp; Motor</a> → <a href="/en/adapters">Adapters</a> → <a href="/en/field-issues">Testing</a></p>
      </div>
      <a class="btn btn-primary" href="/en/design-guide">Research &amp; Design →</a>
    </div>

    <div class="ui-card task-card">
      <div class="task-card-header">
        <span class="task-card-tag">03 · Researcher / Product Strategist / Sourcing</span>
        <h3 class="task-card-title">Explore and compare</h3>
        <p class="task-card-path"><strong>Path:</strong> <a href="/en/locks">Catalog</a> → <a href="/en/competitors">Competitors</a> → <a href="/en/competitors-timeline">Timeline</a> → <a href="/en/standards">Standards</a> → <a href="/en/data">Data Hub</a></p>
      </div>
      <a class="btn btn-primary" href="/en/data">Explore &amp; Compare →</a>
    </div>
  </div>
</section>"""

    # 4. Search bar
    search_placeholder = "搜索品牌、锁具型号、尺寸或技术问题…" if is_zh else "Search brands, lock models, dimensions, or technical queries…"
    search_btn_text = "搜索" if is_zh else "Search"
    search_bar = f"""<div class="home-search-bar" role="search">
  <form action="/{lang}/search" method="get" class="search-form">
    <input type="search" name="q" class="search-input" placeholder="{search_placeholder}" aria-label="{search_placeholder}" />
    <button type="submit" class="btn btn-primary search-btn">{search_btn_text}</button>
  </form>
</div>"""

    # 7. Competitor Spotlight (3-4 models with verified photos)
    comp_title = "竞品研究精选" if is_zh else "Featured Competitor Benchmarks"
    comp_desc = "已核验实物图鉴的全球主流后装智能锁动力架构与机械传动基准：" if is_zh else "Powertrain benchmarks and mechanical transmission profiles of leading global retrofit locks:"
    
    comp_cards = [
        {
            "id": "switchbot-lock-pro",
            "name": "SwitchBot Lock Pro",
            "img": "/assets/competitors/photos/switchbot-lock-pro-front.jpg",
            "spec_zh": "免换锁芯夹持旋钮 / 铝合金一体机身 / 直流减速电机",
            "spec_en": "Thumbturn Clamp / Unibody Aluminum / DC Geared Motor"
        },
        {
            "id": "nuki-smart-lock-ultra",
            "name": "Nuki Smart Lock Ultra",
            "img": "/assets/competitors/photos/nuki-smart-lock-ultra-front.webp",
            "spec_zh": "半换锁（专用高安全锁芯） / 无刷电机 / 内置锂电",
            "spec_en": "Semi-replacement (Dedicated Cylinder) / Brushless Motor / Li-ion"
        },
        {
            "id": "loqed-touch",
            "name": "LOQED Touch Smart Lock",
            "img": "/assets/competitors/photos/loqed-touch-front.jpg",
            "spec_zh": "整锁替换方案 / 欧标重型插芯 / 金属高齿比齿轮箱",
            "spec_en": "Full Replacement / Heavy Mortise / High-ratio Metal Gearbox"
        },
        {
            "id": "yale-linus-l2",
            "name": "Yale Linus Smart Lock L2",
            "img": "/assets/competitors/photos/yale-linus-l2-front.jpg",
            "spec_zh": "欧标内侧旋钮/钥匙夹装 / 双离合锁芯协同 / Matter",
            "spec_en": "Euro Thumbturn/Key Clamp / Emergency Clutch / Matter"
        }
    ]
    
    comp_cards_html = []
    for c in comp_cards:
        c_spec = c["spec_zh"] if is_zh else c["spec_en"]
        comp_cards_html.append(f"""    <div class="ui-card competitor-spotlight-card">
      <div class="competitor-spotlight-media">
        <img src="{c['img']}" alt="{c['name']}" loading="lazy" width="220" height="220" />
      </div>
      <div class="competitor-spotlight-body">
        <h3 class="competitor-spotlight-title">{c['name']}</h3>
        <p class="competitor-spotlight-spec">{c_spec}</p>
        <a class="btn btn-secondary" href="/{lang}/competitors-{c['id']}">{('查看技术拆解 →' if is_zh else 'Tear-down Specs →')}</a>
      </div>
    </div>""")
    
    spotlight_grid = "\n".join(comp_cards_html)
    all_comp_btn = "查看全部 12 款主流竞品深度评测与规格对比 →" if is_zh else "View All 12 Retrofit Smart Lock Benchmarks &amp; Specs →"
    
    comp_html = f"""<section class="home-section" aria-label="{comp_title}">
  <h2 class="home-section-title">{comp_title}</h2>
  <p class="home-section-desc">{comp_desc}</p>
  <div class="competitor-spotlight-grid">
{spotlight_grid}
  </div>
  <div class="section-footer-cta">
    <a class="btn btn-secondary" href="/{lang}/competitors">{all_comp_btn}</a>
  </div>
</section>"""

    # 8. Data & Sources Confidence
    data_title = "数据置信度四档规范" if is_zh else "Four-Tier Data Confidence Architecture"
    if is_zh:
        data_html = f"""<section class="home-section" aria-label="{data_title}">
  <h2 class="home-section-title">{data_title}</h2>
  <p class="home-section-desc">全站数据严格执行四档置信度标识与物理隔离红线，未核验参数不进生产标准：</p>
  <div class="confidence-badges-bar">
    <div class="confidence-badge-item">
      <span class="badge badge--verified">★ 官方资料 (Verified)</span>
      <span class="confidence-desc">厂商原始手册、官方规格书与实验室检测台架实测</span>
    </div>
    <div class="confidence-badge-item">
      <span class="badge badge--pending">待核 (Pending)</span>
      <span class="confidence-desc">一手来源缺失或参数待实机拆解测定，需谨慎参考</span>
    </div>
    <div class="confidence-badge-item">
      <span class="badge badge--hypo">工程假设 (Engineering Hypo)</span>
      <span class="confidence-desc">基于材料力学与传动学建模推导，非实机标称值</span>
    </div>
    <div class="confidence-badge-item">
      <span class="badge badge--unacquired">未获取 (Unacquired)</span>
      <span class="confidence-desc">公开渠道无可靠数据披露，严禁虚构占位数值</span>
    </div>
  </div>
</section>"""
    else:
        data_html = f"""<section class="home-section" aria-label="{data_title}">
  <h2 class="home-section-title">{data_title}</h2>
  <p class="home-section-desc">All repository specifications strictly conform to four rigorous confidence tiers:</p>
  <div class="confidence-badges-bar">
    <div class="confidence-badge-item">
      <span class="badge badge--verified">★ Verified</span>
      <span class="confidence-desc">Manufacturer official datasheet, standard specification, and physical bench test</span>
    </div>
    <div class="confidence-badge-item">
      <span class="badge badge--pending">Pending Review</span>
      <span class="confidence-desc">Lacks verified primary source or awaiting physical teardown measurement</span>
    </div>
    <div class="confidence-badge-item">
      <span class="badge badge--hypo">Engineering Hypothesis</span>
      <span class="confidence-desc">Calculated via classical mechanics and gear train equations</span>
    </div>
    <div class="confidence-badge-item">
      <span class="badge badge--unacquired">Unacquired</span>
      <span class="confidence-desc">No public data disclosed; synthetic placeholder values strictly prohibited</span>
    </div>
  </div>
</section>"""

    # Assemble complete markdown
    content = f"""---
title: {h1}
description: {subtitle}
---

<header class="home-hero-header">
  <h1 class="home-hero-title">{h1}</h1>
  <p class="home-hero-desc">{subtitle}</p>
  {task_chain}
</header>

{tasks_html}

{search_bar}

{{{{gallery}}}}

{comp_html}

{data_html}
"""
    return content

with open("content/pages/zh/index.md", "w", encoding="utf-8") as f:
    f.write(generate_index_markdown("zh"))

with open("content/pages/en/index.md", "w", encoding="utf-8") as f:
    f.write(generate_index_markdown("en"))

print("Updated index.md for zh and en, keeping {{gallery}} in position 5 & 6.")
