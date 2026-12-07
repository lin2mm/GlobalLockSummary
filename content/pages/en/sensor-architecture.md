---
title: "Decoupled Bolt & Door Sensing Architecture & 4D Truth Table"
description: "Engineering analysis of false-lock hazards in retrofitted smart locks, decoupling Door Position Sensors (DPS) and Bolt Position Sensors (BPS) with a 6-state truth table."
slug: "sensor-architecture.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/competitors-brands.html" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Competitors &amp; Architecture
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">SENSOR-ARCHITECTURE &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Hardware Decoupled Sensing
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Decoupled Bolt &amp; Door Sensing &amp; 4D Truth Table</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    In smart lock engineering, equating motor rotation with real physical security is a dangerous pitfall. This guide analyzes hardware decoupling between Door Position Sensors (DPS) and Bolt Position Sensors (BPS).
  </p>
</div>

<div class="key-takeaways" style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 6px; padding: 12px 16px; margin-bottom: 24px; font-size: 0.88rem; line-height: 1.6; color: #334155;">
  <b>Key Takeaways:</b>
  <ol style="margin: 6px 0 0; padding-left: 20px;">
    <li><b>Air-Lock Protrusion Hazard:</b> Single-sensor locks cannot detect if a door is open; extending bolts into open air risks catastrophic frame destruction upon slamming.</li>
    <li><b>Hardware Decoupling:</b> DPS confirms geometric door closure; BPS confirms mechanical deadbolt engagement into the strike plate pocket.</li>
    <li><b>Matter 1.3/1.4 Mapping:</b> Both states map independently to <code>DoorState</code> and <code>LockState</code> clusters without loss of fidelity.</li>
  </ol>
</div>

<h2 id="danger-of-coupling">1. Pitfalls of Single-Sensor Approaches</h2>

<p>Coupling motor encoder rotations directly to lock state causes severe vulnerabilities:</p>

<ul>
  <li><b>Scenario A (Mid-Air Bolt Extension):</b> An auto-lock routine fires while the door is resting ajar against a doormat. The motor completes its 720-degree travel effortlessly. The companion app reports "Securely Locked" despite the property being completely open.</li>
  <li><b>Scenario B (Structural Slam Impact):</b> A bolt extended mid-air is slammed into the architrave or strike edge by wind or inadvertent closing, fracturing internal reduction gears or splitting the timber casing.</li>
</ul>

<h2 id="truth-table">2. Decoupled 4D Physical Truth Table</h2>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.88rem; background: #fff;">
    <thead>
      <tr style="background: var(--th-bg, #0f172a); color: var(--th-fg, #ffffff);">
        <th style="padding: 10px; border: 1px solid #334155; text-align: left;">State Enum</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: center;">DPS (Door)</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: center;">BPS (Bolt)</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: left;">Physical State &amp; Risk Definition</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: center;">Matter Mapping</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: center;">Action &amp; Failsafe</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom: 1px solid #e2e8f0;">
        <td style="padding: 10px; font-weight: 700; color: #16a34a;">STATE_SECURE_LOCKED</td>
        <td style="padding: 10px; text-align: center; background: #f0fdf4;">CLOSED</td>
        <td style="padding: 10px; text-align: center; background: #f0fdf4;">EXTENDED</td>
        <td style="padding: 10px;">Door firmly seated, deadbolt deep in pocket. Fully secure.</td>
        <td style="padding: 10px; text-align: center; font-family: monospace;">Closed / Locked</td>
        <td style="padding: 10px; color: #16a34a;">Standard unlock ready</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0;">
        <td style="padding: 10px; font-weight: 700; color: #2563eb;">STATE_UNLOCKED_READY</td>
        <td style="padding: 10px; text-align: center; background: #eff6ff;">CLOSED</td>
        <td style="padding: 10px; text-align: center; background: #eff6ff;">RETRACTED</td>
        <td style="padding: 10px;">Door resting on spring latch, deadbolt disengaged.</td>
        <td style="padding: 10px; text-align: center; font-family: monospace;">Closed / Unlocked</td>
        <td style="padding: 10px; color: #2563eb;">Permits lock or pull-latch action</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0; background: #fef2f2;">
        <td style="padding: 10px; font-weight: 700; color: #dc2626;">STATE_AIR_LOCK_PROTRUSION</td>
        <td style="padding: 10px; text-align: center; color: #dc2626; font-weight: 700;">OPEN</td>
        <td style="padding: 10px; text-align: center; color: #dc2626; font-weight: 700;">EXTENDED</td>
        <td style="padding: 10px; color: #991b1b; font-weight: 600;">
          <strong>Critical Hazard</strong>: Deadbolt extended into open air. Immediate collision risk.
        </td>
        <td style="padding: 10px; text-align: center; font-family: monospace; color: #dc2626;">Open / Fault</td>
        <td style="padding: 10px; color: #dc2626; font-weight: 700;">Immediate bolt auto-retract &amp; acoustic alarm</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0;">
        <td style="padding: 10px; font-weight: 700; color: #d97706;">STATE_AJAR_UNLOCKED</td>
        <td style="padding: 10px; text-align: center;">OPEN</td>
        <td style="padding: 10px; text-align: center;">RETRACTED</td>
        <td style="padding: 10px;">Door open for passage or left ajar by user.</td>
        <td style="padding: 10px; text-align: center; font-family: monospace;">Open / Unlocked</td>
        <td style="padding: 10px;">Inhibit auto-lock motor rotation; timeout chime</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0; background: #fff7ed;">
        <td style="padding: 10px; font-weight: 700; color: #ea580c;">STATE_MECHANICAL_JAM</td>
        <td style="padding: 10px; text-align: center;">CLOSED</td>
        <td style="padding: 10px; text-align: center; color: #ea580c; font-weight: 700;">MID_TRAVEL</td>
        <td style="padding: 10px;">Door closed, but bolt jammed by weatherstrip back-pressure or strike offset.</td>
        <td style="padding: 10px; text-align: center; font-family: monospace; color: #ea580c;">Closed / Jam</td>
        <td style="padding: 10px; color: #ea580c;">Reverse motor to relieve strain; broadcast alert</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0; background: #fee2e2;">
        <td style="padding: 10px; font-weight: 700; color: #7f1d1d;">STATE_TAMPER_EXTERNAL_FORCE</td>
        <td style="padding: 10px; text-align: center; color: #7f1d1d; font-weight: 700;">FORCED_OPEN</td>
        <td style="padding: 10px; text-align: center; font-weight: 700;">EXTENDED</td>
        <td style="padding: 10px; color: #7f1d1d; font-weight: 700;">
          <strong>Violent Forced Breach</strong>: Deadbolt extended but door position shifts open abruptly.
        </td>
        <td style="padding: 10px; text-align: center; font-family: monospace; color: #7f1d1d;">Open / Tamper</td>
        <td style="padding: 10px; color: #7f1d1d; font-weight: 700;">Trigger local 85dB siren &amp; instant cloud push</td>
      </tr>
    </tbody>
  </table>
</div>
