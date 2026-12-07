import json, re, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

with open(os.path.join(ROOT, 'content/catalog/gallery.json'), 'r', encoding='utf-8') as f:
    gallery = json.load(f)

# Helper to remove CJK from EN
def strip_cjk(text):
    if not text:
        return ""
    cleaned = re.sub(r'[\u4e00-\u9fff\u3400-\u4dbf\uf900-\ufaff\u3000-\u303f\uff01-\uff60\uffe0-\uffe6]', '', text)
    cleaned = re.sub(r'\(\s*\)', '', cleaned)
    cleaned = re.sub(r'\s{2,}', ' ', cleaned)
    return cleaned.strip()

# ==========================================
# 1. GENERATE /zh/euro-locks-overview.md & /en/euro-locks-overview.md
# ==========================================
zh_overview = """---
title: "欧洲门锁统计与图片总览 (European Locks Overview)"
description: "欧洲主流门锁规格统计、实物图谱与后装智能锁兼容性全景总览，涵盖欧标槽型双锁芯、多点联动锁、瑞士圆柱、北欧五金数据及五金测量模版。"
slug: "euro-locks-overview.html"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回全球 8 大工业板块主图库
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">EURO-OVERVIEW · CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px 24px; border-radius: 8px; margin-bottom: 20px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    European Lock Architecture · 欧洲门锁工程基准
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">欧洲门锁统计与图片总览</h1>
  <p style="margin: 0 0 8px; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    欧洲大陆建筑五金以极高标准化程度的 <b>DIN 18252 / EN 1303 槽型锁芯 (17×33×10 mm)</b> 为核心基准，同时在英国、瑞士及北欧地区存在衍生形态。
  </p>
  <div style="font-size: 0.78rem; color: #94a3b8; display: flex; align-items: center; gap: 8px;">
    <span>⚠️ 安全与逃生提示：防火门与紧急逃生改装规范请遵循 EN 179 / EN 1125。</span>
    <a href="#safety-alert" style="color: #38bdf8; text-decoration: underline;">查看底部安全警示与核查清单 ↓</a>
  </div>
</div>

<div class="overview-grid-layout" style="display: flex; flex-direction: column; gap: 28px;">

  <!-- BLOCK 2: 同比例截面示意图 (主图) -->
  <div class="overview-section" id="schematic-section">
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
      <h2 id="proportional-schematic" style="margin: 0; font-size: 1.25rem; font-weight: 700; color: #0f172a;">
        📐 欧洲典型锁芯截面示意图 (按文献数据绘制)
      </h2>
      <span style="font-size: 0.75rem; color: #64748b; background: #f1f5f9; padding: 3px 8px; border-radius: 4px;">按文献标注来源 · 无来源不画</span>
    </div>
    <div class="diagram-wrapper" style="text-align: center; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 20px; box-shadow: 0 2px 6px rgba(15,23,42,0.03);">
      <img src="/assets/img/diagrams/euro-profile-comparison.svg" alt="欧洲典型锁芯截面尺寸对比图 (1:1 同比例示意图)" width="900" height="380" style="max-width: 100%; height: auto; display: inline-block;" />
      <p style="margin: 12px 0 0; font-size: 0.82rem; color: #64748b; line-height: 1.5;">
        <b>图例说明与数据来源：</b>1. <b>Euro DIN 锁芯</b> 截面 17×33×10 mm 依据 DIN 18252 / EN 1303 标准图纸绘制（高可信度）；2. <b>UK 椭圆锁芯</b> 截面 18×32 mm 依据英国多点五金厂技术手册绘制（标定为市场典型示例）；3. <b>Swiss RZ 圆柱锁芯</b> 直径 Ø22 mm 依据 ASSA ABLOY 公开图纸绘制，部分工程标注含义待核；4. <b>北欧锁芯 (Nordic Oval)</b> 长度数据来自 SimonsVoss 3061 (31mm) 与 SALTO DLok，其精确截面外轮廓无公开图纸，本示意图严格不予臆造截面。
      </p>
    </div>
  </div>

  <!-- BLOCK 3: 7 张核心入口卡片 -->
  <div class="overview-section" id="portal-cards-section">
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
      <h2 id="core-portals" style="margin: 0; font-size: 1.25rem; font-weight: 700; color: #0f172a;">
        🚪 欧洲 7 大核心锁型入口
      </h2>
      <span style="font-size: 0.78rem; color: #2563eb; font-weight: 600;">10 秒快速定位锁具架构</span>
    </div>

    <!-- 首屏前 4 张入口卡片 (重点展示) -->
    <div style="font-size: 0.82rem; font-weight: 700; color: #475569; margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.04em;">首屏核心锁型 (Core Mainstream)</div>
    <div class="gallery-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px; margin-bottom: 20px;">
      
      <!-- 1. 欧标槽型双锁芯 + 单点插芯 -->
      <a href="/zh/locks/euro-cylinder-mortise" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1.5px solid #2563eb; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 12px rgba(37,99,235,0.06); transition: transform 0.15s;">
        <div style="height: 120px; background: #eff6ff; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/gallery/eu-19_real.jpg" alt="欧标槽型双锁芯" style="max-height: 100%; max-width: 100%; object-fit: cover; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #2563eb; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">1. 欧标槽型单点锁</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">欧标双锁芯 + 单点插芯</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">DIN 18251 / 18252 标准；夹持或套筒驱动钥匙/旋钮；无需抬把手；扭矩 1.2 N·m。</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">进入锁族页面 →</div>
        </div>
      </a>

      <!-- 2. 欧标锁芯 + 抬把手多点锁 -->
      <a href="/zh/locks/multipoint-upvc" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1.5px solid #059669; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 12px rgba(5,150,105,0.06); transition: transform 0.15s;">
        <div style="height: 120px; background: #ecfdf5; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/gallery/eu-23_real.webp" alt="欧标多点联动锁" style="max-height: 100%; max-width: 100%; object-fit: cover; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #059669; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">2. 欧标抬把手多点锁</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">欧标锁芯 + 抬把手多点锁</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">欧陆入户防盗门主流；机械必须人手上抬把手出舌，电机仅锁闭凸轮，需防死锁。</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #059669;">进入锁族页面 →</div>
        </div>
      </a>

      <!-- 3. 英国 uPVC / 复合门多点锁 -->
      <a href="/zh/locks/multipoint-upvc" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/gallery/eu-23_real.webp" alt="英国多点联动锁" style="max-height: 100%; max-width: 100%; object-fit: cover; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #475569; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">3. 英国 uPVC 多点锁</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">英国 uPVC / 复合门多点锁</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">中心距 92mm PZ；需抬把手；必须选用 TS 007 3 星级防折断锁芯。</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">进入锁族页面 →</div>
        </div>
      </a>

      <!-- 4. 英国 5 拨杆插芯锁 -->
      <a href="/zh/locks/uk-5-lever-mortice" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/gallery/eu-24_real.webp" alt="英国 5 拨杆插芯锁" style="max-height: 100%; max-width: 100%; object-fit: cover; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #475569; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">4. 英式 5 拨杆锁</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">英国 5 拨杆防盗插芯锁</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">BS 3621 / BS 8621；全机械杠杆无锁芯；无外露旋钮，无法直接后装夹持电机。</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">进入锁族页面 →</div>
        </div>
      </a>
    </div>

    <!-- 其余 3 张核心入口卡片 -->
    <div style="font-size: 0.82rem; font-weight: 700; color: #475569; margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.04em;">区域与特色锁型 (Regional &amp; Traditional)</div>
    <div class="gallery-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px;">
      
      <!-- 5. 北欧椭圆锁芯 (新增锁族) -->
      <a href="/zh/locks/nordic-oval-cylinder" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/ui/no-photo.svg" alt="北欧椭圆锁芯" style="max-height: 100%; max-width: 100%; object-fit: contain; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #0f172a; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">5. 北欧椭圆锁芯</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">北欧椭圆锁芯 (斯堪的纳维亚)</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">双螺钉贯穿锁体固定；SimonsVoss 3061 长度基准 (31mm)；需北欧专用适配转接板。</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">进入锁族页面 →</div>
        </div>
      </a>

      <!-- 6. 瑞士圆柱锁芯 (新增锁族) -->
      <a href="/zh/locks/swiss-round-cylinder" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/ui/no-photo.svg" alt="瑞士圆柱锁芯" style="max-height: 100%; max-width: 100%; object-fit: contain; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #0f172a; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">6. 瑞士圆柱锁芯</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">瑞士圆柱锁芯 (RZ Ø22 mm)</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">KESO / ASSA ABLOY Ø22mm 柱体；侧边螺钉固定；Nuki/Tedee 具备专属 RZ 夹具底座。</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">进入锁族页面 →</div>
        </div>
      </a>

      <!-- 7. 英国椭圆锁芯与夜闩 -->
      <a href="/zh/locks/uk-oval-cylinder" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/ui/no-photo.svg" alt="英标椭圆锁芯" style="max-height: 100%; max-width: 100%; object-fit: contain; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #475569; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">7. 英国椭圆与夜闩</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">英国椭圆锁芯与夜闩</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">英国复合门与木门常见；18×32 mm 椭圆身；Yale/Tedee 提供专用英标转接底盘。</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">进入锁族页面 →</div>
        </div>
      </a>
    </div>

    <!-- 德系自动多点锁与逃生门专项折叠区 -->
    <details style="margin-top: 14px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px;">
      <summary style="font-size: 0.84rem; font-weight: 600; color: #334155; cursor: pointer;">
        ➕ 点击展开：德系自动多点锁 (KFV / Siegenia 自动重型防盗) 与意式电控锁特殊说明
      </summary>
      <div style="margin-top: 10px; font-size: 0.80rem; color: #475569; line-height: 1.5;">
        <p style="margin: 0 0 6px;"><b>德系自动多点锁 (KFV / Siegenia / Winkhaus autoLock):</b> 关门时触碰感应触发舌，自动弹出上下重型爪舌或方舌，无需人工上抬把手。但其锁体驱动机构在钥匙反转时阻力较大，要求改装电机扭矩充沛（建议 ≥1.5 N·m）并精确支持两圈（720°）或多圈解扣行程。</p>
        <p style="margin: 0;"><b>意式电动外装箱体锁 (CISA 经典电控锁):</b> 常见于南欧公寓单元门及别墅铁艺大门，自带 12V 螺线管释放锁舌。后装电机通常不直接加装于箱体，更推荐接入电控门禁释放触点。</p>
      </div>
    </details>
  </div>

  <!-- BLOCK 4: 7 大锁型设计对应表 (7行 × 5列) -->
  <div class="overview-section" id="retrofit-matrix-section">
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
      <h2 id="retrofit-matrix" style="margin: 0; font-size: 1.25rem; font-weight: 700; color: #0f172a;">
        📊 欧洲 7 大核心锁型改造设计对照表
      </h2>
      <span style="font-size: 0.75rem; color: #64748b; background: #f1f5f9; padding: 3px 8px; border-radius: 4px;">7 行 × 5 列工规速查</span>
    </div>
    <div class="table-responsive" style="overflow-x: auto; margin-bottom: 12px;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden;">
        <thead style="background: #0f172a; color: #ffffff;">
          <tr>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 22%;">锁型类别 (Lock Family)</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 24%;">后装转接方式 (Retrofit Interface)</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 20%;">要测的关键扭矩</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 16%;">是否需抬把手</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 18%;">扣盒检测要求</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">1. 欧标槽型双锁芯 + 单点插芯</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">夹紧外露锁芯或卡合内侧旋钮/钥匙；需双向应急锁芯</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">≥ 1.2 N·m (EN 1303 规定锁芯工作扭矩上限 1.5 N·m)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">否 (下压即开)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">盒深 ≥20mm；确认方舌完全伸出无干涉</td>
          </tr>
          <tr style="background: #f8fafc;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">2. 欧标锁芯 + 抬把手多点锁</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">内侧夹持锁芯；电机仅驱动锁芯凸轮上锁/解锁</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">≥ 1.5 N·m (联动机构在多点咬合时阻力偏大)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">是 (必须人工抬把手)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">主扣盒深 ≥20mm；上/下副扣盒深 ≥15mm</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">3. 英国 uPVC / 复合门多点锁</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">92mm PZ 长把手面板，电机固定于内侧把手或专用背板</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">≥ 1.5 N·m (克服密封胶条长期挤压阻力)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">是 (必须人工抬把手)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">检查顶部与底部钩舌/滚轮扣盒无下沉卡阻</td>
          </tr>
          <tr style="background: #f8fafc;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">4. 英国 5 拨杆防盗插芯锁</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">无外露锁芯；传统后装电机无法夹持，需整体换锁</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">≥ 2.0 N·m (杠杆重型弹簧与 20mm 方舌)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">否 (钥匙直接推舌)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">重型木门深开槽 (≥22mm)；防撬盒无形变</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">5. 北欧椭圆锁芯 (斯堪的纳维亚)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">内侧双螺栓贯穿固定专用底板；驱动内侧扁尾轴</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">≥ 1.2 N·m (尾轴旋转扭矩)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">否 (下压把手)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">盒深 ≥20mm；配合北欧斜舌平滑倒角</td>
          </tr>
          <tr style="background: #f8fafc;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">6. 瑞士圆柱锁芯 (RZ Ø22 mm)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">专用 22mm 圆环夹紧套套住锁芯；或更换模块化替换芯</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">≥ 1.2 N·m (瑞士标准圆柱摩擦阻力)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">否 (下压把手)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">盒深 ≥20mm；瑞士专用 78mm PZ 锁体</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">7. 英国椭圆锁芯与夜闩</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">英式椭圆转接法兰盘；外装夜闩驱动内侧旋钮/拨片</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">≥ 1.5 N·m (夜闩内置重型反冲弹簧)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">否 (旋转退舌)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">夜闩挂框扣盒需确保斜舌缩进间隙 ≥3mm</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <!-- 下沉子页直达卡片导航 -->
  <div class="overview-section" style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px;">
    <h3 style="margin: 0 0 12px; font-size: 1.05rem; font-weight: 700; color: #0f172a;">
      📚 深度专题与下沉数据子页 (Sub-pages &amp; Deep References)
    </h3>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 14px;">
      
      <a href="/zh/euro-locks-catalog" style="display: block; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px; text-decoration: none; color: inherit; box-shadow: 0 2px 4px rgba(15,23,42,0.02);">
        <div style="font-size: 0.72rem; font-weight: 700; color: #2563eb; text-transform: uppercase; margin-bottom: 4px;">独立图谱子页 · Catalog</div>
        <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 6px;">📋 欧洲 22 款实物锁型图谱全录 →</div>
        <div style="font-size: 0.78rem; color: #64748b; line-height: 1.4;">修正重复 ID、统一 UK 代码、消除同图复用，包含每一款真实实拍图与工程参数。</div>
      </a>

      <a href="/zh/tedee-2022-smart-locks-compared" style="display: block; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px; text-decoration: none; color: inherit; box-shadow: 0 2px 4px rgba(15,23,42,0.02);">
        <div style="font-size: 0.72rem; font-weight: 700; color: #059669; text-transform: uppercase; margin-bottom: 4px;">历史厂商横评 · Literature</div>
        <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 6px;">⚡ Tedee 2022 智能锁对比整理 →</div>
        <div style="font-size: 0.78rem; color: #64748b; line-height: 1.4;">原文全文抓取、重现 4 款智能锁（Tedee/Nuki/Danalock/Yale）尺寸、扭矩与兼容矩阵。</div>
      </a>

    </div>
  </div>

  <!-- 底部安全警示折叠区 (不再霸占首屏) -->
  <div class="overview-section" id="safety-alert">
    <details style="background: #fff1f2; border: 1.5px solid #f43f5e; border-radius: 8px; padding: 16px 20px;" open>
      <summary style="font-size: 1.0rem; font-weight: 700; color: #9f1239; cursor: pointer;">
        ⚠️ 欧洲紧急逃生与防火门改装安全警示 (Fire &amp; Egress Safety Alert)
      </summary>
      <div style="margin-top: 12px; font-size: 0.84rem; color: #881337; line-height: 1.6;">
        <ul style="margin: 0; padding-left: 20px;">
          <li><b>单向紧急逃生 (EN 179 / EN 1125):</b> 欧洲公共建筑与通道逃生门要求在无钥匙状态下按压执手或推杠即可瞬时退舌开门。加装内侧电机若采用死夹手柄或机械锁定结构，<b>严禁破坏原锁体的紧急逃离功能 (Anti-panic / Escape function)</b>。</li>
          <li><b>防火防烟门认证 (EN 1634-1 / DIN 4102-5):</b> 耐火构件严禁在门扇上违规开孔或更换非防火认证五金。若加装后装智能锁导致执手阻尼变大使闭门器无法完全闭合关紧，该防火门将在消防验收中失效。</li>
          <li><b>双向应急锁芯必要性 (BS EN 1303 应急功能 / DIN 18252 双向离合):</b> 在欧洲加装内侧常插钥匙或夹持电机的智能锁前，必须确认锁芯具备双向离合应急功能（即内侧插钥匙/受力状态下，外侧仍可用物理钥匙旋转开启），否则一旦电机死机或电池耗尽，将造成极高成本的破坏性破门。</li>
        </ul>
      </div>
    </details>
  </div>

  <!-- 底部工规量测模版 -->
  <div class="overview-section" style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px;">
    <h3 style="margin: 0 0 10px; font-size: 1.05rem; font-weight: 700; color: #0f172a;">
      📥 欧洲现场锁型测量登记模版 (Lock Measurement Template)
    </h3>
    <p style="margin: 0 0 12px; font-size: 0.82rem; color: #475569; line-height: 1.5;">
      为确保后装工程转接件精确适配，本站制定了 26 项欧洲现场实测工规参数。工程师可直接下载标准模版或在线查阅规范定义。
    </p>
    <div style="display: flex; gap: 10px; flex-wrap: wrap;">
      <a href="/assets/templates/lock_measurement_template.csv" download style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.82rem; font-weight: 600;">
        📥 下载 26 项量测 CSV 模版
      </a>
      <a href="/data/pages/euro-locks-overview.zh.json" target="_blank" style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #ffffff; border: 1px solid #cbd5e1; color: #0f172a; text-decoration: none; border-radius: 4px; font-size: 0.82rem; font-weight: 600;">
        📄 纯文本/JSON 数据备份 (.zh.json)
      </a>
    </div>
  </div>

</div>
"""

# ==========================================
# 2. GENERATE /en/euro-locks-overview.md (Strict 0 CJK)
# ==========================================
en_overview = """---
title: "European Locks Technical Overview & Compatibility Matrix"
description: "Statistical market distribution, verified photo gallery and retrofit compatibility matrix for European locks, including Euro DIN profile, multipoint locks, Swiss round, and Nordic specifications."
slug: "euro-locks-overview.html"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← Back to Global 8 Regional Hardware Gallery
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">EURO-OVERVIEW · CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px 24px; border-radius: 8px; margin-bottom: 20px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    European Lock Architecture · Engineering Baseline
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">European Locks Overview &amp; Specifications</h1>
  <p style="margin: 0 0 8px; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    Continental European door hardware is anchored by the highly standardized <b>DIN 18252 / EN 1303 profile cylinder (17x33x10 mm)</b>, with regional variants across the UK, Switzerland, and Scandinavia.
  </p>
  <div style="font-size: 0.78rem; color: #94a3b8; display: flex; align-items: center; gap: 8px;">
    <span>Fire and emergency egress retrofit compliance must adhere to EN 179 / EN 1125.</span>
    <a href="#safety-alert" style="color: #38bdf8; text-decoration: underline;">View safety checklist at bottom</a>
  </div>
</div>

<div class="overview-grid-layout" style="display: flex; flex-direction: column; gap: 28px;">

  <!-- BLOCK 2: Schematic SVG -->
  <div class="overview-section" id="schematic-section">
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
      <h2 id="proportional-schematic" style="margin: 0; font-size: 1.25rem; font-weight: 700; color: #0f172a;">
        European Cylinder Cross-Section Comparison (Literature Based)
      </h2>
      <span style="font-size: 0.75rem; color: #64748b; background: #f1f5f9; padding: 3px 8px; border-radius: 4px;">Sourced From Published Literature</span>
    </div>
    <div class="diagram-wrapper" style="text-align: center; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 20px; box-shadow: 0 2px 6px rgba(15,23,42,0.03);">
      <img src="/assets/img/diagrams/euro-profile-comparison.svg" alt="European cylinder cross section comparison" width="900" height="380" style="max-width: 100%; height: auto; display: inline-block;" />
      <p style="margin: 12px 0 0; font-size: 0.82rem; color: #64748b; line-height: 1.5;">
        <b>Legend &amp; Source Verification:</b> 1. <b>Euro DIN Cylinder</b> profile 17x33x10 mm based on DIN 18252 / EN 1303 official standards; 2. <b>UK Oval Cylinder</b> profile 18x32 mm based on UK multipoint catalog samples; 3. <b>Swiss RZ Cylinder</b> diameter 22 mm based on ASSA ABLOY published drawings, with internal rib tolerances pending field review; 4. <b>Nordic Oval Cylinder</b> length data referenced from SimonsVoss 3061 (31mm) and SALTO DLok, cross-sectional contours omitted due to absence of verified public engineering drawings.
      </p>
    </div>
  </div>

  <!-- BLOCK 3: 7 Portal Cards -->
  <div class="overview-section" id="portal-cards-section">
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
      <h2 id="core-portals" style="margin: 0; font-size: 1.25rem; font-weight: 700; color: #0f172a;">
        Top 7 European Lock Families
      </h2>
      <span style="font-size: 0.78rem; color: #2563eb; font-weight: 600;">Identify Architecture in 10 Seconds</span>
    </div>

    <!-- First 4 Mainstream Portals for Above-the-Fold View -->
    <div style="font-size: 0.82rem; font-weight: 700; color: #475569; margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.04em;">Primary Mainstream Families</div>
    <div class="gallery-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px; margin-bottom: 20px;">
      
      <!-- 1. Euro Profile Mortise -->
      <a href="/en/locks/euro-cylinder-mortise" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1.5px solid #2563eb; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 12px rgba(37,99,235,0.06); transition: transform 0.15s;">
        <div style="height: 120px; background: #eff6ff; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/gallery/eu-19_real.jpg" alt="Euro cylinder mortise lock" style="max-height: 100%; max-width: 100%; object-fit: cover; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #2563eb; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">1. Euro Cylinder Single Point</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">Euro Profile + Mortise Case</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">DIN 18251 / 18252; clamps onto cylinder collar or thumbturn; no handle lift needed; 1.2 N.m torque.</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">View Lock Family</div>
        </div>
      </a>

      <!-- 2. Euro Multipoint Lift to Lock -->
      <a href="/en/locks/multipoint-upvc" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1.5px solid #059669; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 12px rgba(5,150,105,0.06); transition: transform 0.15s;">
        <div style="height: 120px; background: #ecfdf5; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/gallery/eu-23_real.webp" alt="Euro multipoint lock" style="max-height: 100%; max-width: 100%; object-fit: cover; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #059669; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">2. Euro Multipoint Lift-to-Lock</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">Euro Profile Multipoint Lock</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">Mandatory upward handle lift required to throw locking points before motor rotates cam.</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #059669;">View Lock Family</div>
        </div>
      </a>

      <!-- 3. UK Multipoint -->
      <a href="/en/locks/multipoint-upvc" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/gallery/eu-23_real.webp" alt="UK uPVC multipoint lock" style="max-height: 100%; max-width: 100%; object-fit: cover; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #475569; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">3. UK uPVC Multipoint</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">UK uPVC &amp; Composite Doors</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">92mm PZ distance; lift-to-lock operation; TS 007 3-star anti-snap rating strongly recommended.</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">View Lock Family</div>
        </div>
      </a>

      <!-- 4. UK 5-Lever Mortice -->
      <a href="/en/locks/uk-5-lever-mortice" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/gallery/eu-24_real.webp" alt="UK 5-lever mortice lock" style="max-height: 100%; max-width: 100%; object-fit: cover; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #475569; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">4. UK 5-Lever Mortice</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">UK 5-Lever Mortice Lock</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">BS 3621 / BS 8621; purely mechanical lever pack with no external cylinder; complete replacement needed.</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">View Lock Family</div>
        </div>
      </a>
    </div>

    <!-- Remaining 3 Families -->
    <div style="font-size: 0.82rem; font-weight: 700; color: #475569; margin-bottom: 8px; text-transform: uppercase; letter-spacing: 0.04em;">Regional &amp; Traditional Families</div>
    <div class="gallery-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 16px;">
      
      <!-- 5. Nordic Oval -->
      <a href="/en/locks/nordic-oval-cylinder" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/ui/no-photo.svg" alt="Nordic oval cylinder" style="max-height: 100%; max-width: 100%; object-fit: contain; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #0f172a; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">5. Nordic Oval Cylinder</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">Nordic Oval Cylinder</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">Dual through-screw fixing; SimonsVoss 3061 benchmark (31mm length); requires specialized Nordic adapter plate.</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">View Lock Family</div>
        </div>
      </a>

      <!-- 6. Swiss Round -->
      <a href="/en/locks/swiss-round-cylinder" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/ui/no-photo.svg" alt="Swiss round cylinder" style="max-height: 100%; max-width: 100%; object-fit: contain; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #0f172a; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">6. Swiss Round Cylinder</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">Swiss Round Profile (RZ 22mm)</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">KESO / ASSA ABLOY 22mm round body; lateral set-screw retention; supported via dedicated RZ clamp brackets.</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">View Lock Family</div>
        </div>
      </a>

      <!-- 7. UK Oval & Rim -->
      <a href="/en/locks/uk-oval-cylinder" style="text-decoration: none; color: inherit; display: flex; flex-direction: column; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 6px rgba(15,23,42,0.04); transition: transform 0.15s;">
        <div style="height: 120px; background: #f8fafc; display: flex; align-items: center; justify-content: center; position: relative;">
          <img src="/assets/img/ui/no-photo.svg" alt="UK oval cylinder" style="max-height: 100%; max-width: 100%; object-fit: contain; width: 100%;" />
          <span style="position: absolute; top: 6px; left: 6px; background: #475569; color: #ffffff; font-size: 0.70rem; font-weight: 700; padding: 2px 6px; border-radius: 3px;">7. UK Oval &amp; Rim Nightlatch</span>
        </div>
        <div style="padding: 12px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
          <div>
            <h3 style="margin: 0 0 4px; font-size: 0.96rem; font-weight: 700; color: #0f172a;">UK Oval Cylinder &amp; Nightlatch</h3>
            <p style="margin: 0; font-size: 0.78rem; color: #64748b; line-height: 1.4;">Common in British residential doors; 18x32 mm profile; rim surface nightlatches require tailpiece drive motor.</p>
          </div>
          <div style="margin-top: 8px; font-size: 0.76rem; font-weight: 600; color: #2563eb;">View Lock Family</div>
        </div>
      </a>
    </div>

    <details style="margin-top: 14px; background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px;">
      <summary style="font-size: 0.84rem; font-weight: 600; color: #334155; cursor: pointer;">
        Special Note on German Automatic Multipoint Locks (KFV / Siegenia autoLock) &amp; Italian Rim Electric Locks
      </summary>
      <div style="margin-top: 10px; font-size: 0.80rem; color: #475569; line-height: 1.5;">
        <p style="margin: 0 0 6px;"><b>German Automatic Multipoint (KFV / Siegenia):</b> Auxiliary latch triggers automatically upon door closure, deploying hooks without lifting handle. High key retraction resistance requires motor torque of at least 1.5 N.m and 720 degree multi-turn rotation.</p>
        <p style="margin: 0;"><b>Italian Electric Rim Locks (CISA):</b> Common in apartment gates. Direct retrofit motor installation on box is rarely practical; electric strike integration is standard.</p>
      </div>
    </details>
  </div>

  <!-- BLOCK 4: Design Comparison Table -->
  <div class="overview-section" id="retrofit-matrix-section">
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 12px;">
      <h2 id="retrofit-matrix" style="margin: 0; font-size: 1.25rem; font-weight: 700; color: #0f172a;">
        European Hardware Retrofit Engineering Matrix
      </h2>
      <span style="font-size: 0.75rem; color: #64748b; background: #f1f5f9; padding: 3px 8px; border-radius: 4px;">7 Rows x 5 Columns Summary</span>
    </div>
    <div class="table-responsive" style="overflow-x: auto; margin-bottom: 12px;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; overflow: hidden;">
        <thead style="background: #0f172a; color: #ffffff;">
          <tr>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 22%;">Lock Family</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 24%;">Retrofit Interface</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 20%;">Key Required Torque</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 16%;">Handle Lift Required</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 18%;">Strike Pocket Check</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">1. Euro DIN Profile Single Mortise</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Clamps onto protruding cylinder body or key/turnpiece; dual clutch required</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">1.2 N.m minimum (EN 1303 specifies max 1.5 N.m operating torque)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">No (Down-lever unlatch)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Depth 20mm min; verify complete deadbolt throw</td>
          </tr>
          <tr style="background: #f8fafc;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">2. Euro Profile Multipoint Lock</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Internal motor unit rotates key/thumbturn to lock cam only</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">1.5 N.m minimum (to overcome multi-point linkage binding)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">Yes (Manual lift required)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Main pocket 20mm; aux pockets 15mm</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">3. UK uPVC &amp; Composite Multipoint</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">92mm PZ escutcheon plate; motor attaches via extended backplate</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">1.5 N.m minimum (to overcome weatherseal resistance)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">Yes (Manual lift required)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Verify zero sagging in top/bottom roller pockets</td>
          </tr>
          <tr style="background: #f8fafc;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">4. UK 5-Lever Mortice Lock</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">No exposed cylinder; add-on clamp motor incompatible; requires full replacement</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">2.0 N.m minimum (heavy lever spring pack)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">No (Key drives bolt)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Heavy timber box pocket depth 22mm min</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">5. Nordic Oval Cylinder</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Dual through-bolts secure dedicated baseplate; connects to tailpiece</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">1.2 N.m minimum (tailpiece rotation torque)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">No (Down-lever unlatch)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Pocket depth 20mm min; smooth strike chamfer</td>
          </tr>
          <tr style="background: #f8fafc;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">6. Swiss Round Profile (RZ 22mm)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Specialized 22mm collar clamp ring; or modular replacement cylinder</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">1.2 N.m minimum (Swiss round frictional torque)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">No (Down-lever unlatch)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Pocket depth 20mm min; Swiss 78mm PZ case</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">7. UK Oval Cylinder &amp; Nightlatch</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">UK oval adapter flange; rim lock motor couples to surface thumbturn</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">1.5 N.m minimum (heavy internal rim spring)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #16a34a; font-weight: 600;">No (Turn to retract)</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Rim strike clearance 3mm min for deadlatch pin</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>

  <!-- Deep Subpages -->
  <div class="overview-section" style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px;">
    <h3 style="margin: 0 0 12px; font-size: 1.05rem; font-weight: 700; color: #0f172a;">
      Deep Sub-pages &amp; Verified Literature Records
    </h3>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 14px;">
      
      <a href="/en/euro-locks-catalog" style="display: block; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px; text-decoration: none; color: inherit; box-shadow: 0 2px 4px rgba(15,23,42,0.02);">
        <div style="font-size: 0.72rem; font-weight: 700; color: #2563eb; text-transform: uppercase; margin-bottom: 4px;">Sub-Catalog Page</div>
        <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 6px;">European 22 Lock Models Catalog</div>
        <div style="font-size: 0.78rem; color: #64748b; line-height: 1.4;">Corrected unique IDs, unified UK codes, zero duplicate images, and engineering parameters.</div>
      </a>

      <a href="/en/tedee-2022-smart-locks-compared" style="display: block; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px; text-decoration: none; color: inherit; box-shadow: 0 2px 4px rgba(15,23,42,0.02);">
        <div style="font-size: 0.72rem; font-weight: 700; color: #059669; text-transform: uppercase; margin-bottom: 4px;">Vendor Benchmark</div>
        <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 6px;">Tedee 2022 Smart Locks Comparison</div>
        <div style="font-size: 0.78rem; color: #64748b; line-height: 1.4;">Full text capture and reproduced matrices for Tedee, Nuki, Danalock, and Yale Linus.</div>
      </a>

    </div>
  </div>

  <!-- Safety Warning Box -->
  <div class="overview-section" id="safety-alert">
    <details style="background: #fff1f2; border: 1.5px solid #f43f5e; border-radius: 8px; padding: 16px 20px;" open>
      <summary style="font-size: 1.0rem; font-weight: 700; color: #9f1239; cursor: pointer;">
        Fire &amp; Emergency Egress Safety Alert (EN 179 / EN 1125 Compliance)
      </summary>
      <div style="margin-top: 12px; font-size: 0.84rem; color: #881337; line-height: 1.6;">
        <ul style="margin: 0; padding-left: 20px;">
          <li><b>Emergency Egress (EN 179 / EN 1125):</b> Escape doors require immediate mechanical unlatching upon depressing the handle or crash bar without key operation. Retrofit actuators must never impede the lock escape function.</li>
          <li><b>Fire Resistance Compliance (EN 1634-1 / DIN 4102-5):</b> Fire-rated door assemblies prohibit uncertified mechanical drilling or modifications. If motor resistance prevents the door closer from latching fully, the fire certification is voided.</li>
          <li><b>Dual-Clutch Emergency Cylinder Mandatory:</b> Before retrofitting any motorized clamp over an interior key or cylinder, verify the cylinder features dual-clutch emergency capability (BS EN 1303 / DIN 18252 double clutching). If the motor or battery fails, exterior physical key override is strictly mandatory.</li>
        </ul>
      </div>
    </details>
  </div>

  <!-- Measurement Template -->
  <div class="overview-section" style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px;">
    <h3 style="margin: 0 0 10px; font-size: 1.05rem; font-weight: 700; color: #0f172a;">
      Field Lock Measurement Template
    </h3>
    <p style="margin: 0 0 12px; font-size: 0.82rem; color: #475569; line-height: 1.5;">
      To ensure exact fitment of retrofit adapters, download our 26-parameter bilingual CSV measurement specification sheet.
    </p>
    <div style="display: flex; gap: 10px; flex-wrap: wrap;">
      <a href="/assets/templates/lock_measurement_template.csv" download style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.82rem; font-weight: 600;">
        Download 26-Parameter CSV Template
      </a>
      <a href="/data/pages/euro-locks-overview.en.json" target="_blank" style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #ffffff; border: 1px solid #cbd5e1; color: #0f172a; text-decoration: none; border-radius: 4px; font-size: 0.82rem; font-weight: 600;">
        JSON Machine-Readable Spec (.en.json)
      </a>
    </div>
  </div>

</div>
"""

with open(os.path.join(ROOT, 'content/pages/zh/euro-locks-overview.md'), 'w', encoding='utf-8') as f:
    f.write(zh_overview)

with open(os.path.join(ROOT, 'content/pages/en/euro-locks-overview.md'), 'w', encoding='utf-8') as f:
    f.write(en_overview)

print("Saved zh and en euro-locks-overview.md")
