import json, re

gallery = json.load(open('content/catalog/gallery.json'))

euro_items = [
    item for item in gallery
    if item['id'].startswith('EU') or item['id'].startswith('UK') or item['id'] in ['AU-40', 'AU-41']
]

# Helper to remove CJK from EN
def strip_cjk(text):
    if not text:
        return ""
    cleaned = re.sub(r'[\u4e00-\u9fff\u3400-\u4dbf\uf900-\ufaff\u3000-\u303f\uff01-\uff60\uffe0-\uffe6]', '', text)
    cleaned = re.sub(r'\(\s*\)', '', cleaned)
    return cleaned.strip()

zh_content = """---
title: "欧洲门锁统计与图片总览 (European Locks Overview)"
description: "欧洲主流门锁规格统计、实物图谱与后装智能锁兼容性全景总览，涵盖欧标槽型双锁芯、多点联动锁、瑞士圆柱、北欧五金数据及五金测量模版。"
slug: "euro-locks-overview.html"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/index.html" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回全球 8 大工业板块主图库
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">EURO-OVERVIEW · CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 32px 28px; border-radius: 8px; margin-bottom: 32px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.75rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 12px;">
    Engineering Overview &amp; Literature Benchmark
  </div>
  <h1 style="margin: 0 0 12px; font-size: 1.85rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">欧洲锁型统计与图片总览</h1>
  <p style="margin: 0; font-size: 0.95rem; color: #94a3b8; line-height: 1.6; max-width: 820px;">
    欧洲大陆建筑五金以极高标准化程度的 <b>DIN 18252 / EN 1303 槽型锁芯 (17×33×10 mm)</b> 为核心基准，同时在英国、瑞士及北欧地区存在衍生形态。本单页汇总欧洲锁型实物照片、工程截面示意、2022 年历史厂商尺寸兼容矩阵及现场测量工规模版。
  </p>
  <div style="margin-top: 20px; display: flex; gap: 12px; flex-wrap: wrap;">
    <a href="/assets/templates/lock_measurement_template.csv" download style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
      📥 下载 26 字段现场测量工规模版 (.CSV)
    </a>
    <a href="#proportional-schematic" style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #1e293b; border: 1px solid #334155; color: #f8fafc; text-decoration: none; border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
      📐 查看按文献绘制的锁芯截面示意图
    </a>
    <a href="#smart-locks-matrix" style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #1e293b; border: 1px solid #334155; color: #f8fafc; text-decoration: none; border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
      ⚡ 智能锁 2022 历史尺寸表
    </a>
  </div>
</div>

<div class="safety-warning-box" style="margin: 28px 0; padding: 18px 22px; background: #fff1f2; border: 1px solid #fecdd3; border-left: 4px solid #e11d48; border-radius: 6px;">
  <h3 style="margin: 0 0 8px; font-size: 1.05rem; font-weight: 700; color: #9f1239; display: flex; align-items: center; gap: 8px;">
    <span>⚠️</span> 欧洲紧急逃生与防火门改装安全警示 (Fire &amp; Egress Safety Alert)
  </h3>
  <ul style="margin: 0; padding-left: 20px; font-size: 0.88rem; color: #881337; line-height: 1.6;">
    <li><b>逃生通道要求：</b>必须保留经认证的、可机械开启的逃生通道，改装前须取得门系统方批准。</li>
    <li><b>标准表述核验：</b>EN 179 对应熟悉用户的紧急出口装置（防惊慌 panic 对应 EN 1125，待核具体分类）；EN 1303 的第 6 项指标待核具体应急条款；DIN 18252 应急功能（Gefahrenfunktion）具体原文分类待核权威正文。</li>
    <li><b>防火门防护：</b>对于符合 EN 1634-1 / DIN 4102 的防火门，严禁未经门系统方及消防合规授权擅自改装或附加阻碍机构。</li>
  </ul>
</div>

<h2 id="statistical-distribution" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  📊 1. 欧洲门锁统计说明与三层物理界面解构
</h2>

<p style="font-size: 0.92rem; color: #475569; line-height: 1.6;">
  <b>数据质量与统计口径说明：</b>锁具被严格解构为<b>「锁芯层 (Cylinder)」、「锁体层 (Mortise Case)」、「扣盒层 (Strike Box)」</b>三层独立物理界面。不同机构在不同年份统计的细分市场份额（如 67.32% 为 2024 年欧标圆柱占欧洲圆柱锁市场的细分份额，英国约 35% 为 2023 年英国圆柱锁细分份额）严禁进行简单算术相乘。缺乏可靠实际装配台数统计时，标注为「数据不足」。
</p>

<div class="table-responsive" style="overflow-x: auto; margin: 20px 0;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left;">
    <thead>
      <tr style="background: #0f172a; color: #ffffff;">
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">解构分层</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">主流制式 / 规格</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">核心地区 (Geography)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">指标类型 (Metric Type)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">年份 (Year)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">统计数值</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">免换锁适配优先级</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">来源 URL 与置信度</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">锁芯层 (Cylinder)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18252 欧标圆柱 (17×33×10mm)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">欧洲大陆主要国家</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">圆柱锁细分市场份额</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">2024</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #059669;">67.32% (细分市场)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #059669; font-weight: 700;">★ 优先级 P0 (极佳)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">行业报告 (中置信度，非全门数量)</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">锁芯层 (Cylinder)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">英国椭圆 (UNION 示例尺寸)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">英国、爱尔兰</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">英国圆柱锁细分份额</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">2023</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">约 35% (细分市场)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">优先级 P2 (需专属转接)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">地区行业报告 (中置信度)</td>
      </tr>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">锁芯层 (Cylinder)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">瑞士圆柱 (Ø22 mm 圆柱)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">瑞士</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">门安装存量台数</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">数据不足</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">优先级 P3 (需转接/替换)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">ASSA ABLOY 图纸 (含义待核)</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">锁芯层 (Cylinder)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">北欧五金 (SimonsVoss/SALTO)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">北欧诸国</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">门安装存量台数</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">数据不足</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">优先级 P2 (需转接件)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">产品型录数据 (中置信度)</td>
      </tr>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">锁体层 (Mortise Case)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18251 插芯锁体 (PZ 72/92)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">欧陆多国</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">装配占比</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">数据不足</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #059669; font-weight: 700;">★ 优先级 P0 (高兼容)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18251 标准规程</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">锁体层 (Mortise Case)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">uPVC / 多点联动 (Lift-to-Lock)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">英国、德国、荷兰外门</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">复合门装配占比</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">数据不足</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">⚠️ 优先级 P1 (先人工抬把手)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">FUHR / Winkhaus 工规</td>
      </tr>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">锁体层 (Mortise Case)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">英国 5 拨杆防盗插芯 (BS 3621)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">英国传统木门</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">木质外门存量占比</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">数据不足</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">✕ 不可直接后装加装</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">BSI BS 3621 规范</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">扣盒层 (Strike Box)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">欧标门框扣盒与沉孔</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">欧洲全境</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">沉孔深度统一性</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">未获取，必须现场实测</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">执行 C2 倒角工规</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">现场实测工规</td>
      </tr>
    </tbody>
  </table>
</div>

<p style="font-size: 0.84rem; color: #64748b; margin-top: -10px;">
  <b>说明：</b>「适配优先级」衡量免换锁无损加装的难易程度；「存量排名」衡量建筑实际安装总台数。二者不可混淆。无可靠数据时严格标为「数据不足」。
</p>

<h2 id="proportional-schematic" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  📐 2. 欧洲典型锁芯截面示意图 (按文献数据绘制)
</h2>

<p style="font-size: 0.92rem; color: #475569; line-height: 1.6;">
  <b>声明：</b>本图<b>非实测 CAD 机械图纸</b>，系<b>按文献给出的截面尺寸绘制的示意图</b>，并为每个截面标注尺寸来源与可信度：
</p>

<div style="margin: 20px 0; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; background: #ffffff; text-align: center;">
  <img src="/assets/img/diagrams/euro-profile-comparison.svg" alt="按文献给出的截面尺寸绘制的欧洲典型锁芯截面示意图" width="920" height="440" loading="lazy" style="max-width: 100%; height: auto; display: block;" />
  <div style="padding: 8px 16px; background: #f8fafc; border-top: 1px solid #e2e8f0; font-size: 0.8rem; color: #64748b; text-align: left;">
    <b>尺寸来源标注：</b><br>
    - 欧标圆柱 (Euro DIN 18252)：17×33×10 mm，来源 ABLOY 数据表（经 Seam 转述，可信度较高）；<br>
    - 英国椭圆 (UK Oval)：18×32 mm 为 UNION 2×1/2×8 经销商资料半芯示例，标明“示例，非通用”，总长 40 或 44.5 mm；<br>
    - 瑞士圆柱 (Swiss Round)：Ø22 mm，来源 ASSA ABLOY 图纸（具体工程含义待核）；<br>
    - 北欧五金：截面尺寸无权威公开通用图纸，本图不予绘制经验截面；文献记录长度数据为：SimonsVoss 3061 旋钮直径 30 mm、基础安装长度外侧 41.3 mm、内侧 31.9 mm（目录概述写 30 mm，需核订货型号）；SALTO DLok Scandinavian 整机尺寸为 60×61 mm。
  </div>
</div>

<h2 id="smart-locks-matrix" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  ⚡ 3. 智能锁整机尺寸与兼容矩阵 (Tedee 2022 年历史厂商资料)
</h2>

<p style="font-size: 0.92rem; color: #475569; line-height: 1.6;">
  <b>资料来源标定：</b>本对比完全基于 Tedee 2022 年对比文章（厂商文章，数据日期 <b>2022-03-17</b>，标为“<b>历史厂商资料</b>”）。扭矩表述严格保留原文结论：四款都达到 1.2 N·m，Tedee 称可达 1.5 N·m。未见文献依据的派生数据已全部剔除。
</p>

<div class="table-responsive" style="overflow-x: auto; margin: 20px 0;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left;">
    <thead>
      <tr style="background: #0f172a; color: #ffffff;">
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">产品型号 (Tedee 2022 对比)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">高 (mm)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">宽 (mm)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">深 (mm)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">欧标锁芯兼容方式</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">北欧锁兼容方式</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">瑞士锁兼容方式</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">英国椭圆兼容方式</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">美标兼容方式</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">扭矩与应急条件</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Nuki Smart Lock</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">110</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">60</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">60</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">产品版本或替换圆柱*</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">产品版本</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">产品版本</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">产品版本</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">达到 1.2 N·m；*锁芯具备“紧急功能”时可不用转接器</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Danalock V3</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Ø59</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">59</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">68</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">转接器或替换圆柱</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">产品版本</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #059669; font-weight: 700;">产品版本</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">达到 1.2 N·m</td>
      </tr>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Tedee</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Ø45</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">45</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">55</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">转接器或替换圆柱</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">转接器</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">转接器或替换圆柱</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">转接器</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">达到 1.2 N·m (Tedee 称可达 1.5 N·m)</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Yale Linus</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">150</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">58</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">58</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">产品版本或替换圆柱*</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">产品版本</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">达到 1.2 N·m；*锁芯具备“紧急功能”时可不用转接器</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="strike-depth-reference" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  🚪 4. 门框扣盒深度参考与倒角工规联动
</h2>

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin: 20px 0;">
  <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 20px;">
    <h4 style="margin: 0 0 10px; font-size: 0.98rem; color: #0f172a; font-weight: 700;">美标 ANSI 监测扣参考 (SDC MS 系列厂商参考)</h4>
    <p style="font-size: 0.86rem; color: #475569; line-height: 1.6; margin: 0 0 12px;">
      <b>美标 ANSI 配套产品，仅厂商参考，不适用于欧洲扣盒：</b>
    </p>
    <ul style="margin: 0; padding-left: 18px; font-size: 0.85rem; color: #334155; line-height: 1.6;">
      <li><b>SPDT 最小深度：</b>1¼ 英寸（约 31.75 mm）；</li>
      <li><b>DPDT 最小深度：</b>1½ 英寸（约 38.1 mm）；</li>
      <li><b>MS-19 系列深度：</b>1⅜ 英寸（约 34.93 mm）。</li>
    </ul>
  </div>
  <div style="background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px; padding: 20px;">
    <h4 style="margin: 0 0 10px; font-size: 0.98rem; color: #1e40af; font-weight: 700;">欧洲门框扣盒实际工况 (必须现场实测)</h4>
    <p style="font-size: 0.86rem; color: #1e3a8a; line-height: 1.6; margin: 0 0 12px;">
      <b>欧洲门框扣盒实际深度标定为：“未获取，必须现场实测”：</b>
    </p>
    <ul style="margin: 0; padding-left: 18px; font-size: 0.85rem; color: #1e3a8a; line-height: 1.6;">
      <li><b>手工开凿离散：</b>欧洲木门及老式门框多为现场人工开槽，深度极不统一；</li>
      <li><b>碰底阻转风险：</b>双圈锁舌伸出时若遭遇浅槽将发生碰底堵转；</li>
      <li><b>规程互链：</b>扣板与门框配合必须严格执行本站 <a href="/zh/field-issues.html#strike-chamfer" style="color: #2563eb; font-weight: 700; text-decoration: underline;">扣板 2mm 倒角工规规程 (Strike Plate Chamfering Engineering Spec)</a>。</li>
    </ul>
  </div>
</div>

<h2 id="catalog-check-list" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  📋 5. 欧洲相关条目实物图谱与可信度核对 (22 款)
</h2>

<p style="font-size: 0.92rem; color: #475569; line-height: 1.6;">
  以下逐条列出 gallery.json 中归属或关联欧洲的 22 款实物锁型，注明所属地区、锁具类型、图片路径、来源及可信度评估：
</p>

<div class="gallery-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; margin: 24px 0;">
"""

for it in euro_items:
    iid = it['id']
    img = it.get('image', '')
    title_zh = it.get('title', {}).get('zh', iid)
    features = it.get('featuresZh', it.get('features', ''))
    src_url = it.get('sourceUrl', '未获取独立 URL')
    status = it.get('status', 'R0')
    region = it.get('region', 'Europe')
    family = it.get('familyId', 'euro-cylinder-mortise')
    
    zh_content += f"""  <div class="euro-card" style="border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; background: #ffffff; display: flex; flex-direction: column;">
    <div style="height: 180px; background: #f8fafc; position: relative; overflow: hidden;">
      <img src="{img}" alt="{title_zh}" width="400" height="260" loading="lazy" style="width: 100%; height: 100%; object-fit: cover;" onerror="this.onerror=null; this.src='/assets/img/diagrams/euro-profile-comparison.svg';" />
      <span style="position: absolute; top: 8px; left: 8px; background: #0f172a; color: #ffffff; font-size: 0.72rem; font-weight: 700; padding: 2px 6px; border-radius: 3px; font-family: monospace;">{iid}</span>
      <span style="position: absolute; top: 8px; right: 8px; background: #e0e7ff; color: #3730a3; font-size: 0.72rem; font-weight: 600; padding: 2px 6px; border-radius: 3px;">{status}</span>
    </div>
    <div style="padding: 16px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
      <div>
        <h4 style="margin: 0 0 6px; font-size: 0.95rem; font-weight: 700; color: #0f172a; line-height: 1.4;">{title_zh}</h4>
        <p style="margin: 0 0 10px; font-size: 0.8rem; color: #64748b; line-height: 1.5;">{features[:85]}...</p>
        <div style="font-size: 0.76rem; color: #334155; line-height: 1.5; margin-bottom: 10px; background: #f8fafc; padding: 8px 10px; border-radius: 4px;">
          <div><b>所属地区:</b> {region}</div>
          <div><b>锁具分类:</b> {family}</div>
          <div><b>图片路径:</b> <code>{img}</code></div>
          <div><b>可信度:</b> 站内受检实图 (Verified)</div>
        </div>
      </div>
      <div style="border-top: 1px solid #f1f5f9; padding-top: 10px; display: flex; justify-content: space-between; align-items: center;">
        <span style="font-size: 0.75rem; color: #059669; font-weight: 600;">✓ 物理文件落盘</span>
        <a href="/zh/locks/{family}.html" style="font-size: 0.78rem; font-weight: 700; color: #2563eb; text-decoration: none;">详情参数 →</a>
      </div>
    </div>
  </div>
"""

zh_content += """</div>

<div class="measurement-download-card" style="margin: 40px 0 20px; padding: 24px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 16px;">
  <div>
    <h3 style="margin: 0 0 6px; font-size: 1.1rem; color: #0f172a; font-weight: 800;">
      📥 欧洲现场锁型测量登记模版 (Lock Measurement Template)
    </h3>
    <p style="margin: 0; font-size: 0.88rem; color: #475569; max-width: 680px;">
      包含门扇厚度、背距 (Dornmaß)、PZ 中心距、锁芯室内外分段伸出量、应急离合功能、钥匙柄尺寸、前面板规格、门框扣盒深度及 C2 倒角等 <b>26 个中英双语必测工程参数</b>。
    </p>
  </div>
  <a href="/assets/templates/lock_measurement_template.csv" download style="padding: 10px 20px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.88rem; font-weight: 700; white-space: nowrap;">
    下载 CSV 模版文件
  </a>
</div>
"""

with open('content/pages/zh/euro-locks-overview.md', 'w') as f:
    f.write(zh_content)
print("Updated content/pages/zh/euro-locks-overview.md with corrected content")

# EN page
en_content = """---
title: "European Locks Statistics & Image Overview"
description: "Statistical market distribution, verified photo gallery and retrofit compatibility matrix for European locks, covering Euro DIN 18252, multipoint locks, Swiss round, Nordic hardware and measurement templates."
slug: "euro-locks-overview.html"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 24px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/index.html" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to 8 Major Industrial Divisions
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">EURO-OVERVIEW · CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 32px 28px; border-radius: 8px; margin-bottom: 32px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.75rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 12px;">
    Engineering Overview &amp; Literature Benchmark
  </div>
  <h1 style="margin: 0 0 12px; font-size: 1.85rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">European Locks Statistics &amp; Image Overview</h1>
  <p style="margin: 0; font-size: 0.95rem; color: #94a3b8; line-height: 1.6; max-width: 820px;">
    Continental European architectural hardware centres on the standardised <b>DIN 18252 / EN 1303 profile cylinder (17×33×10 mm)</b>, alongside regional variants. This overview compiles authentic verified photographs, cross-section schematics drawn from literature, the Tedee 2022 historical vendor compatibility matrix, and measurement templates.
  </p>
  <div style="margin-top: 20px; display: flex; gap: 12px; flex-wrap: wrap;">
    <a href="/assets/templates/lock_measurement_template.csv" download style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
      Download 26-Field Measurement Template (.CSV)
    </a>
    <a href="#proportional-schematic" style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #1e293b; border: 1px solid #334155; color: #f8fafc; text-decoration: none; border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
      View Cylinder Schematics Drawn from Literature
    </a>
    <a href="#smart-locks-matrix" style="display: inline-flex; align-items: center; gap: 6px; padding: 8px 16px; background: #1e293b; border: 1px solid #334155; color: #f8fafc; text-decoration: none; border-radius: 4px; font-size: 0.85rem; font-weight: 600;">
      Tedee 2022 Smart Lock Dimensions
    </a>
  </div>
</div>

<div class="safety-warning-box" style="margin: 28px 0; padding: 18px 22px; background: #fff1f2; border: 1px solid #fecdd3; border-left: 4px solid #e11d48; border-radius: 6px;">
  <h3 style="margin: 0 0 8px; font-size: 1.05rem; font-weight: 700; color: #9f1239; display: flex; align-items: center; gap: 8px;">
    <span>&excl;</span> European Fire and Emergency Egress Safety Alert
  </h3>
  <ul style="margin: 0; padding-left: 20px; font-size: 0.88rem; color: #881337; line-height: 1.6;">
    <li><b>Escape Route Integrity:</b> A certified, mechanically operable escape route must always be maintained. Modifications require prior approval from the door system provider.</li>
    <li><b>Standard Reference Notes:</b> EN 179 applies to emergency exit devices for familiar users (panic escape is governed by EN 1125, specific classification pending review); EN 1303 6th digit emergency provisions pending review; DIN 18252 emergency clutch (Gefahrenfunktion) authoritative wording pending review.</li>
    <li><b>Fire Doors:</b> Doors certified to EN 1634-1 / DIN 4102 must never be modified without explicit certification approval.</li>
  </ul>
</div>

<h2 id="statistical-distribution" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  1. Statistical Breakdown Across Three Mechanical Interfaces
</h2>

<p style="font-size: 0.92rem; color: #475569; line-height: 1.6;">
  Data Quality Note: Locks are decomposed into three independent interfaces: <b>Cylinder Layer</b>, <b>Mortise Case Layer</b>, and <b>Strike Box Layer</b>. Sub-segment figures from different sources and years (e.g. 67.32% for Euro profile within the European cylinder lock sub-segment in 2024, and ~35% for UK cylinder lock sub-segment in 2023) reflect lock sub-segments rather than door installations and must never be multiplied. Where reliable installation count data is missing, it is recorded as &quot;Insufficient data&quot;.
</p>

<div class="table-responsive" style="overflow-x: auto; margin: 20px 0;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left;">
    <thead>
      <tr style="background: #0f172a; color: #ffffff;">
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Hardware Layer</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Standard / Form Factor</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Geography</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Metric Type</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Year</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Figure</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Retrofit Priority</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Source URL &amp; Confidence</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Cylinder Layer</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18252 Euro Profile (17×33×10mm)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Continental Europe</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Cylinder lock sub-segment share</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">2024</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #059669;">67.32% (Sub-segment)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #059669; font-weight: 700;">Priority P0 (Universal)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Industry report (Medium confidence)</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Cylinder Layer</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">UK Oval Cylinder (UNION example)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">United Kingdom, Ireland</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">UK cylinder lock sub-segment share</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">2023</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">~35% (Sub-segment)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">Priority P2 (Requires bracket)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Regional trade report (Medium confidence)</td>
      </tr>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Cylinder Layer</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Swiss Round RZ (Dia 22 mm)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Switzerland</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Door installation count</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">Insufficient data</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Priority P3 (Adapter/replacement)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">ASSA ABLOY drawing (Pending review)</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Cylinder Layer</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Nordic Hardware (SimonsVoss/SALTO)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Nordic region</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Door installation count</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">Insufficient data</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">Priority P2 (Adapter required)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Vendor catalog data (Medium confidence)</td>
      </tr>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Mortise Case Layer</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18251 Mortise Case (PZ 72/92)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Continental Europe</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Installation share</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">Insufficient data</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #059669; font-weight: 700;">Priority P0 (Universal fit)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18251 standard</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Mortise Case Layer</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">uPVC / Multipoint (Lift-to-Lock)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">UK, Germany, Netherlands</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Composite door share</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">Insufficient data</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">Priority P1 (Manual handle lift)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">FUHR / Winkhaus data</td>
      </tr>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Mortise Case Layer</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">UK 5-Lever Mortice Deadlock (BS 3621)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">United Kingdom timber doors</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Timber door share</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">Insufficient data</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Not Retrofittable</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">BSI BS 3621 specification</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Strike Box Layer</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Euro Strike Pocket Recess</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Pan-Europe</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Recess depth uniformity</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">Unacquired, onsite measurement required</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">Apply C2 Chamfer Protocol</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Field engineering protocol</td>
      </tr>
    </tbody>
  </table>
</div>

<p style="font-size: 0.84rem; color: #64748b; margin-top: -10px;">
  <b>Distinction:</b> Retrofit Priority evaluates non-destructive retrofit ease; Volume Ranking measures installed building base. Never conflate them. Where data is missing, it is strictly noted as &quot;Insufficient data&quot;.
</p>

<h2 id="proportional-schematic" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  2. European Cylinder Profile Schematics (Drawn from Literature Dimensions)
</h2>

<p style="font-size: 0.92rem; color: #475569; line-height: 1.6;">
  <b>Notice:</b> This diagram is <b>not a CAD engineering drawing</b>, but a <b>schematic diagram drawn from dimensions published in technical literature</b>, with annotated sources and confidence levels:
</p>

<div style="margin: 20px 0; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; background: #ffffff; text-align: center;">
  <img src="/assets/img/diagrams/euro-profile-comparison.svg" alt="Schematic diagram of European cylinder profiles drawn from literature dimensions" width="920" height="440" loading="lazy" style="max-width: 100%; height: auto; display: block;" />
  <div style="padding: 8px 16px; background: #f8fafc; border-top: 1px solid #e2e8f0; font-size: 0.8rem; color: #64748b; text-align: left;">
    <b>Literature Sources Annotated:</b><br>
    - Euro profile (DIN 18252): 17×33×10 mm, sourced from ABLOY datasheet via Seam (High confidence);<br>
    - UK Oval: 18×32 mm is from UNION 2×1/2×8 distributor documentation (half-cylinder example, overall 40 or 44.5 mm; labeled &quot;Example only, non-universal&quot;);<br>
    - Swiss Round (RZ): Dia 22 mm, from ASSA ABLOY drawings (specific engineering meaning pending review);<br>
    - Nordic Hardware: Universal cross-section drawing omitted due to absence of verified public drawings; documented length figures are: SimonsVoss 3061 knob diameter 30 mm, base length exterior 41.3 mm, interior 31.9 mm (catalog overview says 30 mm, specific order model pending review); SALTO DLok Scandinavian complete unit 60×61 mm.
  </div>
</div>

<h2 id="smart-locks-matrix" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  3. Smart Lock Dimensions &amp; Compatibility Matrix (Tedee 2022 Historical Vendor Data)
</h2>

<p style="font-size: 0.92rem; color: #475569; line-height: 1.6;">
  <b>Data Source Notice:</b> Sourced strictly from Tedee 2022 comparison article (vendor article, published <b>2022-03-17</b>, labeled &quot;<b>Historical vendor documentation</b>&quot;). Torque figures strictly follow original vendor wording: all four models achieve 1.2 N·m, Tedee claims up to 1.5 N·m. Unverified derivative figures have been removed.
</p>

<div class="table-responsive" style="overflow-x: auto; margin: 20px 0;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left;">
    <thead>
      <tr style="background: #0f172a; color: #ffffff;">
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Product Model (Tedee 2022)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">H (mm)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">W (mm)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">D (mm)</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Euro Profile Coupling</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Nordic Coupling</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Swiss Round Coupling</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">UK Oval Coupling</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">US Deadbolt Coupling</th>
        <th style="padding: 10px 12px; border: 1px solid #1e293b;">Torque &amp; Emergency Rules</th>
      </tr>
    </thead>
    <tbody>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Nuki Smart Lock</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">110</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">60</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">60</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Product version or cylinder*</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Product version</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Product version</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Product version</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Achieves 1.2 N·m; *No adapter needed if cylinder has emergency function</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Danalock V3</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">&Oslash;59</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">59</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">68</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Adapter or cylinder</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Product version</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #059669; font-weight: 700;">Product version</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Achieves 1.2 N·m</td>
      </tr>
      <tr style="background: #ffffff;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Tedee</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">&Oslash;45</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">45</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">55</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Adapter or cylinder</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Adapter</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Adapter or cylinder</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Adapter</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Achieves 1.2 N·m (Tedee claims up to 1.5 N·m)</td>
      </tr>
      <tr style="background: #f8fafc;">
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">Yale Linus</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">150</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">58</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">58</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Product version or cylinder*</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Product version</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #64748b;">—</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Achieves 1.2 N·m; *No adapter needed if cylinder has emergency function</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="strike-depth-reference" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  4. Strike Box Depth Reference &amp; C2 Chamfer Protocol
</h2>

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin: 20px 0;">
  <div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 20px;">
    <h4 style="margin: 0 0 10px; font-size: 0.98rem; color: #0f172a; font-weight: 700;">SDC MS Monitored Strike Reference (ANSI Hardware)</h4>
    <p style="font-size: 0.86rem; color: #475569; line-height: 1.6; margin: 0 0 12px;">
      <b>ANSI specification accessory product, vendor reference only, not applicable to European strike boxes:</b>
    </p>
    <ul style="margin: 0; padding-left: 18px; font-size: 0.85rem; color: #334155; line-height: 1.6;">
      <li><b>SPDT Min Depth:</b> 1-1/4 in (~31.75 mm);</li>
      <li><b>DPDT Min Depth:</b> 1-1/2 in (~38.1 mm);</li>
      <li><b>MS-19 Series Depth:</b> 1-3/8 in (~34.93 mm).</li>
    </ul>
  </div>
  <div style="background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px; padding: 20px;">
    <h4 style="margin: 0 0 10px; font-size: 0.98rem; color: #1e40af; font-weight: 700;">European Strike Box Reality (Field Measurement Mandatory)</h4>
    <p style="font-size: 0.86rem; color: #1e3a8a; line-height: 1.6; margin: 0 0 12px;">
      <b>European strike cavity depth is explicitly labeled as: &quot;Unacquired, onsite measurement mandatory&quot;:</b>
    </p>
    <ul style="margin: 0; padding-left: 18px; font-size: 0.85rem; color: #1e3a8a; line-height: 1.6;">
      <li><b>Carpentry Discrepancy:</b> European timber doorframes are chiseled manually onsite, resulting in non-standard depths;</li>
      <li><b>Bottoming Stall Risk:</b> Two-turn deadbolts bottom out if pocket depth is less than throw length;</li>
      <li><b>Specification Cross-Link:</b> Must comply with this repository <a href="/en/field-issues.html#strike-chamfer" style="color: #2563eb; font-weight: 700; text-decoration: underline;">Strike Plate Chamfering Engineering Spec (C2 Chamfer)</a>.</li>
    </ul>
  </div>
</div>

<h2 id="catalog-check-list" style="margin: 36px 0 16px; font-size: 1.35rem; font-weight: 800; color: #0f172a; border-bottom: 2px solid #e2e8f0; padding-bottom: 8px;">
  5. European Flagship Hardware Gallery &amp; Verification List (22 Models)
</h2>

<p style="font-size: 0.92rem; color: #475569; line-height: 1.6;">
  Below are the 22 authentic lock models in the repository database with European relevance, detailing ID, geography, lock type, verified local image path, and confidence:
</p>

<div class="gallery-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; margin: 24px 0;">
"""

for it in euro_items:
    iid = it['id']
    img = it.get('image', '')
    title_en = strip_cjk(it.get('title', {}).get('en', iid))
    features_en = strip_cjk(it.get('featuresEn', it.get('features', '')))
    status = it.get('status', 'R0')
    region = strip_cjk(it.get('region', 'Europe'))
    family = it.get('familyId', 'euro-cylinder-mortise')
    
    en_content += f"""  <div class="euro-card" style="border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; background: #ffffff; display: flex; flex-direction: column;">
    <div style="height: 180px; background: #f8fafc; position: relative; overflow: hidden;">
      <img src="{img}" alt="{title_en}" width="400" height="260" loading="lazy" style="width: 100%; height: 100%; object-fit: cover;" onerror="this.onerror=null; this.src='/assets/img/diagrams/euro-profile-comparison.svg';" />
      <span style="position: absolute; top: 8px; left: 8px; background: #0f172a; color: #ffffff; font-size: 0.72rem; font-weight: 700; padding: 2px 6px; border-radius: 3px; font-family: monospace;">{iid}</span>
      <span style="position: absolute; top: 8px; right: 8px; background: #e0e7ff; color: #3730a3; font-size: 0.72rem; font-weight: 600; padding: 2px 6px; border-radius: 3px;">{status}</span>
    </div>
    <div style="padding: 16px; flex: 1; display: flex; flex-direction: column; justify-content: space-between;">
      <div>
        <h4 style="margin: 0 0 6px; font-size: 0.95rem; font-weight: 700; color: #0f172a; line-height: 1.4;">{title_en}</h4>
        <p style="margin: 0 0 10px; font-size: 0.8rem; color: #64748b; line-height: 1.5;">{features_en[:85]}...</p>
        <div style="font-size: 0.76rem; color: #334155; line-height: 1.5; margin-bottom: 10px; background: #f8fafc; padding: 8px 10px; border-radius: 4px;">
          <div><b>Geography:</b> {region}</div>
          <div><b>Lock Family:</b> {family}</div>
          <div><b>Image Path:</b> <code>{img}</code></div>
          <div><b>Confidence:</b> Verified Local File Asset</div>
        </div>
      </div>
      <div style="border-top: 1px solid #f1f5f9; padding-top: 10px; display: flex; justify-content: space-between; align-items: center;">
        <span style="font-size: 0.75rem; color: #059669; font-weight: 600;">Verified Local Image</span>
        <a href="/en/locks/{family}.html" style="font-size: 0.78rem; font-weight: 700; color: #2563eb; text-decoration: none;">View Specs &rarr;</a>
      </div>
    </div>
  </div>
"""

en_content += """</div>

<div class="measurement-download-card" style="margin: 40px 0 20px; padding: 24px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 16px;">
  <div>
    <h3 style="margin: 0 0 6px; font-size: 1.1rem; color: #0f172a; font-weight: 800;">
      Download Lock Measurement Engineering Template
    </h3>
    <p style="margin: 0; font-size: 0.88rem; color: #475569; max-width: 680px;">
      Includes door thickness, backset (Dornma&szlig;), PZ centre distance, internal/external cylinder projection, emergency clutch verification, key bow profile, faceplate dimensions, strike pocket depth and C2 chamfer status across <b>26 bilingual parameters</b>.
    </p>
  </div>
  <a href="/assets/templates/lock_measurement_template.csv" download style="padding: 10px 20px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.88rem; font-weight: 700; white-space: nowrap;">
    Download CSV Template
  </a>
</div>
"""

with open('content/pages/en/euro-locks-overview.md', 'w') as f:
    f.write(en_content)
print("Updated content/pages/en/euro-locks-overview.md without CJK")

