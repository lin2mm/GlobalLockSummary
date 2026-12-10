---
title: "Autonomous Doorframe Sensing Module & Micro-Watt Power Budget"
description: "Engineering design of a strike-pocket wireless sensor module decoupling deadbolt throw detection with sub-microamp standby and multi-year coin cell longevity."
slug: "doorframe-sensor-module.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/sensor-architecture.html" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Sensor Architecture &amp; Truth Table
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">DOORFRAME-MODULE &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Autonomous Strike Sensing
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Doorframe Sensing Module &amp; Micro-Watt Architecture</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    The retrofit lock motor sits inside the door leaf and cannot inspect the interior of the frame strike box. Embedding a dedicated micro-power sensing module inside the strike pocket is the gold standard.
  </p>
</div>

<div class="key-takeaways" style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 6px; padding: 12px 16px; margin-bottom: 24px; font-size: 0.88rem; line-height: 1.6; color: #334155;">
  <b>Module Specifications (MOD-DFS-01):</b>
  <ul style="margin: 6px 0 0; padding-left: 20px;">
    <li><b>Compact Form Factor:</b> 42.0 x 18.0 x 6.5 mm; mounts inside standard European/ANSI strike dust boxes.</li>
    <li><b>Power Longevity:</b> Single CR2450 coin cell (620mAh) with <b>0.45µA</b> quiescent sleep current yielding over <b>3.5 years</b> of operational life at 50 cycles/day.</li>
    <li><b>Triple Sensing:</b> TMR nanoamp magnetic door alignment + tactile strike plunger switch + ultra-low-power accelerometer for tamper detection.</li>
  </ul>
</div>

<h2 id="power-budget">1. Power Budget &amp; Mathematical Battery Life Derivation</h2>

<div style="background: #f1f5f9; padding: 16px; border-radius: 6px; font-family: monospace; font-size: 0.88rem; margin-bottom: 20px; line-height: 1.6;">
  <strong>Daily Energy Consumption Model:</strong><br>
  Q_sleep = I_sleep &times; 24h = 0.45 &micro;A &times; 24h = 10.8 &micro;Ah/day<br>
  Q_events = 50 events &times; (4.8 mA &times; 12 ms) = 2.88 &micro;Ah/day<br>
  Q_beacon = 24 &times; (4.8 mA &times; 3 ms) = 0.345 &micro;Ah/day<br>
  <strong>Total Daily Consumption: Q_total = 14.025 &micro;Ah/day</strong><br><br>
  <strong>CR2450 Nominal Capacity:</strong> 620 mAh<br>
  <strong>Expected Field Service Life:</strong> &gt; 3.5 Years (derated for chemical shelf-life self-discharge).
</div>

<h2 id="strike-box-integration">2. Strike Box Mechanical Integration</h2>

<p>European DIN deadbolts extend 20mm into the frame strike box:</p>

<ul>
  <li>The module mounts behind the strike box with a spring-loaded plunger requiring 1.5N force;</li>
  <li>The tactile electrical contact only triggers when bolt penetration depth exceeds <b>16.5mm</b>;</li>
  <li>If the door is ajar and the bolt protrudes mid-air without entering the strike plate, no trigger occurs, safeguarding the system from false lock states.</li>
</ul>
