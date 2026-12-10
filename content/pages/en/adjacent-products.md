---
title: "Adjacent Smart Hardware Survey & Cross-Domain Learnings (Adjacent Products)"
description: "Engineering survey of retrofit approaches in adjacent smart building hardware: contact sensors, window actuators, motorized shades, cabinet locks, and electric strikes — factual analysis, transferable principles, and why residential entrance locks cannot copy them directly."
slug: "adjacent-products.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Retrofit Design Guide
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">ADJACENT-SYSTEMS &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Hardware Architecture Survey &middot; Cross-Domain Hardware
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Adjacent Hardware Retrofit Survey &amp; Engineering Takeaways</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    Residential door locks carry intense life-safety and physical security constraints. By reviewing adjacent building hardware retrofits—window contact sensors, window openers, motorized blinds, smart cabinet locks, and commercial electric strikes—we extract useful ultra-low-power sensing methods while clarifying why these architectures <b>cannot be transplanted directly onto residential deadbolts</b>.
  </p>
</div>

<h2 id="adjacent-survey-table">1. Comparison Across Five Adjacent Hardware Categories</h2>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: fully; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Hardware Domain</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Retrofit Mechanism &amp; Factual Basis</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Source &amp; Confidence</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Transferable Principle</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Why Entrance Doors Cannot Copy It</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">1. Magnetic Contact Sensors</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Adhesive reed switch or Hall-effect IC on the frame paired with a magnet on the sash</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B<br/>(Smart home vendor specs)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Sub-microamp zero-quiescent sleep (open circuit until door motion triggers hardware interrupt)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Only measures leaf proximity; cannot ascertain whether the deadbolt has penetrated the strike pocket</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">2. Retrofit Window Latches</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Adhesive linear micro-actuator pulling the sash crescent latch or espagnolette bar</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence C<br/>(Window actuator vendor docs)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Linear stroke calibration and soft-stall position sensing</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Window latches require only 0.2&ndash;0.5 N&middot;m; entrance doors require &ge;2.0 N&middot;m, easily stripping compact micro-actuator teeth</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">3. Motorized Shades &amp; Curtains</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Rubber roller clamping onto a track or beaded chain, moving the drape via friction</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B<br/>(Commercial curtain robot specs)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Spring-loaded self-adjusting clamps that accommodate variable extrusion tolerances</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Friction wheel slip is acceptable on curtains, but zero mechanical slip is tolerated on physical entrance deadbolts</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">4. Electronic Cabinet &amp; Drawer Locks</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Concealed internal solenoid or micro-motor latch released via RFID/NFC through wood</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B<br/>(Furniture hardware catalogs)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Ultra-compact strike pocket latch detection that breaks battery power when retracted</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">No emergency mechanical keyway; fragile lateral pry resistance (&lt;500 N vs. 5,000 N for EN 12209)</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">5. Commercial Electric Strikes</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Replaces standard frame strike plate with an electro-mechanically released pivoting keeper</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence A<br/>(ASSA ABLOY Access Control spec)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Integrated frame-side microswitches confirm latch depression directly into the keeper cavity</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Requires channeled 12V/24V hardwired mains cabling, completely violating tenant non-destructive retrofit rules</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="cross-domain-conclusions">2. Transferable Insights &amp; Inviolable Boundaries</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">Engineering Takeaways</h3>
  <ul style="font-size: 0.88rem; color: #334155; line-height: 1.7; margin-bottom: 0;">
    <li><b>Physical Attack Resistance:</b> Cabinet and window robots optimize for motorized convenience. Entrance smart retrofits face prybars and card slipping, mandating preservation of base mechanical lock ratings.</li>
    <li><b>Life Safety Egress:</b> A stuck window is an annoyance; a deadlocked entrance door during a structural fire is fatal. Manual egress override remains an uncompromising prerequisite.</li>
    <li><b>Drill-Free Non-Destructive Constraint:</b> Commercial electric strikes deliver definitive strike sensing only through hardwired construction. Residential retrofits must accomplish sensing under battery power without chiseling frames.</li>
  </ul>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  Related Navigation: <a href="/en/design-guide#branch-1" style="color: #2563eb; text-decoration: underline;">Branch 1: Identification &amp; Kinematics</a> &middot; <a href="/en/retrofit-index" style="color: #2563eb; text-decoration: underline;">Retrofit Master Index</a> &middot; <a href="/en/sources-confidence" style="color: #2563eb; text-decoration: underline;">Data Confidence Framework</a>
</div>
