---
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
