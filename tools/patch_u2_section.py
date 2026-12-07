# -*- coding: utf-8 -*-

snapshot_zh = """<h2 id="tedee-2022-snapshot">2022 年主流智能锁横向对比快照 (Tedee 文献整理)</h2>

<div class="reliability-banner" style="background: #fffbeb; border: 1.5px solid #f59e0b; border-radius: 8px; padding: 16px; margin-bottom: 24px;">
  <div style="font-weight: 700; color: #92400e; margin-bottom: 6px;">
    ⚠️ 数据属性声明：【二手参考（厂商自述）】
  </div>
  <div style="font-size: 0.88rem; color: #78350f; line-height: 1.6;">
    本节数据采集自 Tedee 于 2022 年 3 月 21 日发表的官方博客文章《The best smart locks for 2022: tedee, Nuki, Danalock, and Linus compared》（数据采集基准日：2022-03-17）。
    作者在原文开头明确自述“本文章并非完全客观的市场报告，带有主观产品倾向”。
    本站严格遵守客观工程规范，<b>不转存第三方图片与段落，全部图表自绘，所有测试数值仅作为历史文献快照引用，不作为独立实验室公证结论</b>。
    详细完整评测请参阅专用文献页：<a href="/zh/tedee-2022-smart-locks-compared" style="color: #2563eb; text-decoration: underline; font-weight: 600;">Tedee 2022 智能锁横向对比文献与兼容矩阵 →</a>
  </div>
</div>

<div style="margin-bottom: 24px;">
  <h3 style="font-size: 1.1rem; color: #0f172a; margin-bottom: 12px;">1. 尺寸与外凸深度对比 (按比例自绘示意)</h3>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center;">
    <img src="/assets/img/competitors/dimensions-compare-2022.zh.svg" alt="2022 主流智能锁外形尺寸对比图" style="max-width: 100%; height: auto;"/>
    <p style="font-size: 0.82rem; color: #64748b; margin-top: 8px; margin-bottom: 0;">
      注：Danalock V3 原文正文写直径 60 mm，文末表格写 59 mm，属于原始数据冲突，并列标注。机身外凸深度由小到大为：Tedee (55mm) &lt; Yale (58mm) &lt; Nuki (60mm) &lt; Danalock (68mm)。
    </p>
  </div>
</div>

<div style="margin-bottom: 24px;">
  <h3 style="font-size: 1.1rem; color: #0f172a; margin-bottom: 12px;">2. 常见锁芯体系兼容性矩阵</h3>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center;">
    <img src="/assets/img/competitors/compatibility-matrix-2022.zh.svg" alt="2022 智能锁锁芯兼容矩阵图" style="max-width: 100%; height: auto;"/>
  </div>
</div>

<div style="margin-bottom: 24px;">
  <h3 style="font-size: 1.1rem; color: #0f172a; margin-bottom: 12px;">3. 标称续航对比条形图 (厂商自述快照)</h3>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center;">
    <img src="/assets/img/competitors/battery-compare-2022.zh.svg" alt="2022 标称续航对比图" style="max-width: 100%; height: auto;"/>
    <p style="font-size: 0.82rem; color: #64748b; margin-top: 8px; margin-bottom: 0;">
      注：Tedee 原文正文声称最长达 12 个月，表格标为 6-10 个月。所有电池续航均为厂商理想自述，未计入冬季低温衰减或高阻力多点锁工况。
    </p>
  </div>
</div>

<table class="data-table" style="width: 100%; border-collapse: collapse; margin-bottom: 30px; font-size: 0.86rem;">
  <thead>
    <tr style="background: #0f172a; color: #ffffff; text-align: left;">
      <th style="padding: 10px; border: 1px solid #334155;">对比维度</th>
      <th style="padding: 10px; border: 1px solid #334155;">Danalock V3</th>
      <th style="padding: 10px; border: 1px solid #334155;">Nuki Smart Lock 3.0</th>
      <th style="padding: 10px; border: 1px solid #334155;">Tedee PRO (2022版)</th>
      <th style="padding: 10px; border: 1px solid #334155;">Yale Linus L1</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">外形架构与操作</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">圆柱体旋钮 (支持 Twist Assist 助力)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">长方形机身 + 实体环形按键与旋钮</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">超紧凑微型圆柱体 + 中心按键</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">纵向长条椭圆铝合金机身 + 机械大旋钮</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">标称扭矩 (厂商自述)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.5 N·m (原文声称实测 1.2 N·m)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">≥ 1.2 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.8 N·m (文章称可达 1.5–2.0 N·m)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.5 N·m (文章称实测 1.2 N·m)</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">齿轮箱寿命自述</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">未说明</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">未说明</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">自述扭矩不超过 1.2 N·m 时寿命超 10 年</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">未说明</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">历史参考单价 (2022-03)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">约 150 欧元</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">约 150 欧元 (Pro 版约 250 欧元)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">约 280 欧元 (含桥接器套装约 400 欧)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">约 250 欧元</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">AV-Test 安全认证</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">未获认证</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">已通过 (Certified Smart Home)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">已通过 (Certified Smart Home)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">未获认证</td>
    </tr>
  </tbody>
</table>
"""

snapshot_en = """<h2 id="tedee-2022-snapshot">2022 Smart Lock Benchmark Snapshot (Tedee Literature)</h2>

<div class="reliability-banner" style="background: #fffbeb; border: 1.5px solid #f59e0b; border-radius: 8px; padding: 16px; margin-bottom: 24px;">
  <div style="font-weight: 700; color: #92400e; margin-bottom: 6px;">
    ⚠️ Data Classification: [Secondary Reference &middot; Vendor Self-Reported]
  </div>
  <div style="font-size: 0.88rem; color: #78350f; line-height: 1.6;">
    Data in this section is compiled from Tedee's official blog post published on March 21, 2022: <i>"The best smart locks for 2022: tedee, Nuki, Danalock, and Linus compared"</i> (baseline survey date: March 17, 2022).
    The author states at the beginning: <i>"This article is not an objective market report and reflects our own perspective."</i>
    We strictly follow engineering neutrality: <b>no third-party images or paragraphs are copied; all charts are self-drawn SVGs; all specifications serve as historical literature snapshots rather than independent lab certifications</b>.
    For full analysis, see the dedicated literature page: <a href="/en/tedee-2022-smart-locks-compared" style="color: #2563eb; text-decoration: underline; font-weight: 600;">Tedee 2022 Smart Lock Literature &amp; Matrix &rarr;</a>
  </div>
</div>

<div style="margin-bottom: 24px;">
  <h3 style="font-size: 1.1rem; color: #0f172a; margin-bottom: 12px;">1. Dimensions &amp; Depth Comparison (Proportional Schematic)</h3>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center;">
    <img src="/assets/img/competitors/dimensions-compare-2022.en.svg" alt="2022 Smart Lock Dimensions Comparison" style="max-width: 100%; height: auto;"/>
    <p style="font-size: 0.82rem; color: #64748b; margin-top: 8px; margin-bottom: 0;">
      Note: Danalock V3 is stated as 60mm diameter in article text vs 59mm in comparison table. Projection depth rank: Tedee (55mm) &lt; Yale (58mm) &lt; Nuki (60mm) &lt; Danalock (68mm).
    </p>
  </div>
</div>

<div style="margin-bottom: 24px;">
  <h3 style="font-size: 1.1rem; color: #0f172a; margin-bottom: 12px;">2. Cylinder Compatibility Matrix</h3>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center;">
    <img src="/assets/img/competitors/compatibility-matrix-2022.en.svg" alt="2022 Smart Lock Cylinder Compatibility Matrix" style="max-width: 100%; height: auto;"/>
  </div>
</div>

<div style="margin-bottom: 24px;">
  <h3 style="font-size: 1.1rem; color: #0f172a; margin-bottom: 12px;">3. Nominal Battery Life Bar Chart (Vendor Self-Reported)</h3>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center;">
    <img src="/assets/img/competitors/battery-compare-2022.en.svg" alt="2022 Battery Life Comparison" style="max-width: 100%; height: auto;"/>
    <p style="font-size: 0.82rem; color: #64748b; margin-top: 8px; margin-bottom: 0;">
      Note: Tedee states up to 12 months in body text vs 6-10 months in matrix. All values reflect vendor nominal claims, omitting cold winter degradation or high-friction multipoint locks.
    </p>
  </div>
</div>

<table class="data-table" style="width: 100%; border-collapse: collapse; margin-bottom: 30px; font-size: 0.86rem;">
  <thead>
    <tr style="background: #0f172a; color: #ffffff; text-align: left;">
      <th style="padding: 10px; border: 1px solid #334155;">Dimension</th>
      <th style="padding: 10px; border: 1px solid #334155;">Danalock V3</th>
      <th style="padding: 10px; border: 1px solid #334155;">Nuki Smart Lock 3.0</th>
      <th style="padding: 10px; border: 1px solid #334155;">Tedee PRO (2022)</th>
      <th style="padding: 10px; border: 1px solid #334155;">Yale Linus L1</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">Chassis &amp; Interaction</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Cylinder knob (with Twist Assist)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Rectangular body + ring button &amp; knob</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Compact micro cylinder + center push button</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Elongated oval aluminum chassis + knob</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">Nominal Torque (Claimed)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.5 N·m (Article claimed 1.2 N·m tested)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">≥ 1.2 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.8 N·m (Article claimed up to 1.5–2.0 N·m)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.5 N·m (Article claimed 1.2 N·m tested)</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">Gearbox Lifespan Claim</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not stated</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not stated</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Over 10 years when torque &lt; 1.2 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not stated</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">Historical Price (2022-03)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">~150 EUR</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">~150 EUR (Pro ~250 EUR)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">~280 EUR (Bundle with bridge ~400 EUR)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">~250 EUR</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">AV-Test Security Certification</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not certified</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Certified Smart Home Product</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Certified Smart Home Product</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not certified</td>
    </tr>
  </tbody>
</table>
"""

for lang, snap in [('zh', snapshot_zh), ('en', snapshot_en)]:
    p = f'content/pages/{lang}/competitors.md'
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()
    
    if 'tedee-2022-snapshot' not in c:
        # insert before the detailed card section or at end
        c += "\n\n" + snap
        with open(p, 'w', encoding='utf-8') as f:
            f.write(c)
        print(f"Injected 2022 snapshot into {p}")

