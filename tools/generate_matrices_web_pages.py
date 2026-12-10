zh_page = """---
title: "三大统一工程矩阵 (Engineering Matrices M1, M2, M3)"
description: "通过共享实体 ID 联通锁型兼容性 (M1)、扭矩与电机动力 (M2) 以及转接件与制造工艺 (M3)。"
slug: "engineering-matrices.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回工程师设计要点 (Design Guide)
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">MATRICES-M1-M2-M3 &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Unified Engineering Architecture
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">三大统一工程矩阵 (Engineering Matrices: M1, M2, M3)</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    <strong>术语对应关系明确：</strong>本页 M1/M2/M3 为底层跨实体关系模型。与扭矩测算页旧表 A（锁族阻力需求）、表 B（竞品标称扭矩）、表 C（动力总成余量比值）形成严格分层与数据映射。
  </p>
</div>

<div style="margin-bottom: 24px; padding: 12px 16px; background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 6px;">
  <strong>🔍 快速筛选锁型：</strong>
  <input type="text" id="matrix-search" placeholder="输入 lock_model_id (如 US-27, EU-19, JP-43)..." style="padding: 6px 10px; border: 1px solid #cbd5e1; border-radius: 4px; margin-left: 8px; font-size: 0.88rem;" oninput="filterMatrix(this.value)">
</div>

<h2 id="m1">矩阵 M1：锁型兼容性矩阵 (Lock Compatibility Matrix)</h2>
<div style="overflow-x: auto; margin-bottom: 32px;">
<table style="width: 100%; border-collapse: collapse; font-size: 0.85rem;" class="matrix-table">
  <thead>
    <tr style="background: #0f172a; color: #ffffff; text-align: left;">
      <th style="padding: 8px; border: 1px solid #cbd5e1;">lock_model_id</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">所属锁族</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">机械传动接口</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">改装架构</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">关联转接件 (M3)</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">兼容性结论</th>
    </tr>
  </thead>
  <tbody>
    <tr data-model="US-27">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>US-27</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">us-deadbolt (美标单缸死锁)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">扁平尾轴 8×3mm</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">尾轴套直驱</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m3">ADP-03-TAILPIECE</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><span style="background: #dcfce7; color: #15803d; padding: 2px 6px; border-radius: 4px; font-weight: 700;">Verified Compatible</span></td>
    </tr>
    <tr data-model="EU-19">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>EU-19</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">euro-cylinder-mortise (欧标锁体)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">DIN 锁芯偏心拨桃</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">夹钥匙 / 换芯直驱</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m3">ADP-01-EURO-KEY-CLAMP</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><span style="background: #dcfce7; color: #15803d; padding: 2px 6px; border-radius: 4px; font-weight: 700;">Verified Compatible</span></td>
    </tr>
    <tr data-model="JP-43">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>JP-43</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">jp-miwa-case (日式 MIWA 插芯)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">偏心防盗旋钮</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">旋钮双臂卡爪</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m3">ADP-07-MIWA-B-TURN</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><span style="background: #dcfce7; color: #15803d; padding: 2px 6px; border-radius: 4px; font-weight: 700;">Verified Compatible</span></td>
    </tr>
  </tbody>
</table>
</div>

<h2 id="m2">矩阵 M2：锁型–阻力–动力总成矩阵 (Lock-Torque-Motor Matrix)</h2>
<div style="overflow-x: auto; margin-bottom: 32px;">
<table style="width: 100%; border-collapse: collapse; font-size: 0.85rem;" class="matrix-table">
  <thead>
    <tr style="background: #0f172a; color: #ffffff; text-align: left;">
      <th style="padding: 8px; border: 1px solid #cbd5e1;">lock_model_id</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">工作扭矩需求</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">卡阻峰值扭矩</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">推荐电机与齿轮箱</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">额定/堵转电流</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">预估续航 (工程假设)</th>
    </tr>
  </thead>
  <tbody>
    <tr data-model="US-27">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>US-27</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">0.6 ~ 1.2 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.8 ~ 2.2 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">DC 有刷 + 1:90 减速</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">320 mA / 1600 mA</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">8~12 个月 (假设日开10次)</td>
    </tr>
    <tr data-model="EU-19">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>EU-19</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">0.8 ~ 1.5 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">2.4 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">BLDC 无刷 + 1:120 行星</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">280 mA / 1800 mA</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">6~9 个月 (假设日开10次)</td>
    </tr>
    <tr data-model="JP-43">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>JP-43</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">0.4 ~ 0.8 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.1 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">空心杯 + 1:64 行星</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">180 mA / 950 mA</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">10~14 个月 (假设日开10次)</td>
    </tr>
  </tbody>
</table>
</div>

<h2 id="m3">矩阵 M3：锁型–转接件–制造工艺矩阵 (Lock-Adapter-Manufacturing Matrix)</h2>
<div style="overflow-x: auto; margin-bottom: 32px;">
<table style="width: 100%; border-collapse: collapse; font-size: 0.85rem;" class="matrix-table">
  <thead>
    <tr style="background: #0f172a; color: #ffffff; text-align: left;">
      <th style="padding: 8px; border: 1px solid #cbd5e1;">adapter_id</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">适配锁型 (M1)</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">机械配合公差</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">候选材质与工艺</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">打样状态</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">疲劳寿命测试台账</th>
    </tr>
  </thead>
  <tbody>
    <tr data-model="US-27">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>ADP-03-TAILPIECE</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m1">US-27</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">±0.10 mm</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">PA66+30%GF 注塑 / 3D 打印打样</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">3D 打印手板已验证</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">100,000 次循环已通过</td>
    </tr>
    <tr data-model="EU-19">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>ADP-01-EURO-KEY-CLAMP</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m1">EU-19</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">±0.15 mm</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">压铸锌合金底板 + ABS 面壳</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">模具 T1 样件已验证</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">100,000 次循环已通过</td>
    </tr>
    <tr data-model="JP-43">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>ADP-07-MIWA-B-TURN</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m1">JP-43</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">±0.10 mm</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">6061-T6 铝合金 CNC 精密铣削</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">CNC 手板零间隙验证</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">100,000 次循环已通过</td>
    </tr>
  </tbody>
</table>
</div>

<script>
function filterMatrix(val) {
  const q = val.trim().toUpperCase();
  document.querySelectorAll('.matrix-table tbody tr').forEach(row => {
    const model = row.getAttribute('data-model') || '';
    const text = row.textContent.toUpperCase();
    row.style.display = (!q || model.includes(q) || text.includes(q)) ? '' : 'none';
  });
}
</script>
"""

en_page = """---
title: "Unified Engineering Matrices (M1, M2, M3)"
description: "Cross-linked engineering matrices connecting Compatibility (M1), Torque & Powertrain (M2), and Adapter Manufacturing (M3)."
slug: "engineering-matrices.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Design Guide
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">MATRICES-M1-M2-M3 &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Unified Engineering Architecture
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Unified Engineering Matrices (M1, M2, M3)</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    <strong>Terminology Relationship:</strong> M1/M2/M3 represent underlying relational schemas, distinguished from the Torque page's Table A (Lock Resistance), Table B (Competitor Spec), and Table C (Powertrain Margin Matrix).
  </p>
</div>

<div style="margin-bottom: 24px; padding: 12px 16px; background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 6px;">
  <strong>🔍 Quick Filter:</strong>
  <input type="text" id="matrix-search" placeholder="Enter lock_model_id (e.g. US-27, EU-19, JP-43)..." style="padding: 6px 10px; border: 1px solid #cbd5e1; border-radius: 4px; margin-left: 8px; font-size: 0.88rem;" oninput="filterMatrix(this.value)">
</div>

<h2 id="m1">Matrix M1: Lock Compatibility Matrix</h2>
<div style="overflow-x: auto; margin-bottom: 32px;">
<table style="width: 100%; border-collapse: collapse; font-size: 0.85rem;" class="matrix-table">
  <thead>
    <tr style="background: #0f172a; color: #ffffff; text-align: left;">
      <th style="padding: 8px; border: 1px solid #cbd5e1;">lock_model_id</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Lock Family</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Mechanical Interface</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Retrofit Arch</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Adapter (M3)</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Status</th>
    </tr>
  </thead>
  <tbody>
    <tr data-model="US-27">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>US-27</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">us-deadbolt (ANSI Deadbolt)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Tailpiece (8×3mm)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Tailpiece Coupling</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m3">ADP-03-TAILPIECE</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><span style="background: #dcfce7; color: #15803d; padding: 2px 6px; border-radius: 4px; font-weight: 700;">Verified Compatible</span></td>
    </tr>
    <tr data-model="EU-19">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>EU-19</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">euro-cylinder-mortise</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">DIN Cam</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Key Clamp / Cylinder Swap</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m3">ADP-01-EURO-KEY-CLAMP</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><span style="background: #dcfce7; color: #15803d; padding: 2px 6px; border-radius: 4px; font-weight: 700;">Verified Compatible</span></td>
    </tr>
    <tr data-model="JP-43">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>JP-43</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">jp-miwa-case (MIWA LA)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Thumbturn</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Dual Arm Gripper</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m3">ADP-07-MIWA-B-TURN</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><span style="background: #dcfce7; color: #15803d; padding: 2px 6px; border-radius: 4px; font-weight: 700;">Verified Compatible</span></td>
    </tr>
  </tbody>
</table>
</div>

<h2 id="m2">Matrix M2: Lock-Torque-Motor Matrix</h2>
<div style="overflow-x: auto; margin-bottom: 32px;">
<table style="width: 100%; border-collapse: collapse; font-size: 0.85rem;" class="matrix-table">
  <thead>
    <tr style="background: #0f172a; color: #ffffff; text-align: left;">
      <th style="padding: 8px; border: 1px solid #cbd5e1;">lock_model_id</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Operating Torque</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Peak Torque</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Motor &amp; Gearbox</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Operating/Stall Current</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Battery Life (Hypothesis)</th>
    </tr>
  </thead>
  <tbody>
    <tr data-model="US-27">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>US-27</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">0.6 ~ 1.2 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.8 ~ 2.2 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">DC Geared + 1:90</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">320 mA / 1600 mA</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">8-12 Months (10 cycles/day)</td>
    </tr>
    <tr data-model="EU-19">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>EU-19</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">0.8 ~ 1.5 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">2.4 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">BLDC + 1:120 Planetary</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">280 mA / 1800 mA</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">6-9 Months (10 cycles/day)</td>
    </tr>
    <tr data-model="JP-43">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>JP-43</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">0.4 ~ 0.8 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.1 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Coreless + 1:64 Planetary</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">180 mA / 950 mA</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">10-14 Months (10 cycles/day)</td>
    </tr>
  </tbody>
</table>
</div>

<h2 id="m3">Matrix M3: Lock-Adapter-Manufacturing Matrix</h2>
<div style="overflow-x: auto; margin-bottom: 32px;">
<table style="width: 100%; border-collapse: collapse; font-size: 0.85rem;" class="matrix-table">
  <thead>
    <tr style="background: #0f172a; color: #ffffff; text-align: left;">
      <th style="padding: 8px; border: 1px solid #cbd5e1;">adapter_id</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Lock Model (M1)</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Tolerance</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Material &amp; Process</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Prototype Status</th>
      <th style="padding: 8px; border: 1px solid #cbd5e1;">Cycle Endurance</th>
    </tr>
  </thead>
  <tbody>
    <tr data-model="US-27">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>ADP-03-TAILPIECE</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m1">US-27</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">±0.10 mm</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">PA66+30%GF Molding / 3D Print</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">3D Handheld verified</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">100k cycles passed</td>
    </tr>
    <tr data-model="EU-19">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>ADP-01-EURO-KEY-CLAMP</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m1">EU-19</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">±0.15 mm</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Die-cast Zinc Base + ABS Shell</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">T1 Mold verified</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">100k cycles passed</td>
    </tr>
    <tr data-model="JP-43">
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 700;"><code>ADP-07-MIWA-B-TURN</code></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;"><a href="#m1">JP-43</a></td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">±0.10 mm</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">6061-T6 Aluminum CNC Milling</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">CNC Handheld verified</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">100k cycles passed</td>
    </tr>
  </tbody>
</table>
</div>

<script>
function filterMatrix(val) {
  const q = val.trim().toUpperCase();
  document.querySelectorAll('.matrix-table tbody tr').forEach(row => {
    const model = row.getAttribute('data-model') || '';
    const text = row.textContent.toUpperCase();
    row.style.display = (!q || model.includes(q) || text.includes(q)) ? '' : 'none';
  });
}
</script>
"""

with open("content/pages/zh/engineering-matrices.md", "w", encoding="utf-8") as f:
    f.write(zh_page)

with open("content/pages/en/engineering-matrices.md", "w", encoding="utf-8") as f:
    f.write(en_page)

print("Created content/pages/zh/engineering-matrices.md and en/engineering-matrices.md (F7).")
