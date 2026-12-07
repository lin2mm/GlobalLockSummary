---
title: "Lock State Sensing & Strike Bolt Detection Engineering Analysis"
description: "Engineering analysis of smart lock state sensing and strike pocket bolt detection: 4D state truth table, multipoint single-sensor limitations, 4-way sensor comparison, 4-state resistor coding, and FPC tail validation plan (Tier D engineering hypotheses)."
slug: "state-sensing.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Retrofit Design Guide
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">SENSING-ENGINEERING &middot; CC BY 4.0</span>
</div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">Step 4 of 7 (R&D Pipeline)</span>
  <a href="/en/site-map" style="color: #cbd5e1; text-decoration: underline;">View Full Pipeline &rarr;</a>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Engineering Hypothesis &middot; Engineering Hypothesis
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Lock State Sensing &amp; Strike Bolt Detection Analysis</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    A primary failure mode in retrofit smart locks is false "locked" confirmation. This page evaluates actuator position, door position, deadbolt engagement, and multipoint handle lifting states. All schemes and comparisons are <b>designated as Confidence D (engineering hypotheses) or Confidence E (unacquired/pending)</b> without empirical conclusions.
  </p>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  [Key Takeaway]: Select door position sensors and inertial algorithms based on door gap tolerances to eliminate false lock confirmations.
</div>

<h2 id="truth-table">1. State Truth Table: Four-Dimensional States &amp; Locking Validation</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  Rotating a thumbturn to its angular endstop is insufficient to confirm a secure door. Rigorous state estimation requires fusing four distinct physical signals: <b>output actuator position</b>, <b>door position (open/closed)</b>, <b>bolt engagement in the strike box</b>, and <b>multipoint handle lift readiness</b>:
</p>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: fully; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">State Combo</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Actuator Output</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Door Position</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Bolt Engaged</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Handle Lifted (MPL)</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Physical Reality</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Report As Locked?</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S1</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Full Extension</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Closed</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Fully Seated</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Yes (or N/A for single-point)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">Fully Secured</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 700;">OK: Report Locked</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S2</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Full Extension</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Open</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Unseated</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Bolts extended into open air</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">FORBIDDEN: Report Open Alarm</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S3</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Full Extension</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Closed</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Unseated</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Bolt pinned outside strike (false locked)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">FORBIDDEN: Critical Jam Alarm</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S4</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Full Extension</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Closed</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Centre Seated</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">No (Handle not lifted)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">Hooks disengaged / unsealed</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 700;">WARN: Report Handle Not Lifted</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S5</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Stalled / Partial</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Closed</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Partial</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Yes</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Mechanical binding mid-travel</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">FORBIDDEN: Hardware Latch Halt</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S6</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Any</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Offline</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Offline</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #64748b; font-weight: 600;">Frame sensing link lost</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #64748b; font-weight: 700;">WARN: Report Inferred / Unverified</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background: #fff1f2; border: 1.5px solid #f43f5e; border-radius: 6px; padding: 14px 18px; margin-bottom: 24px;">
  <b style="color: #9f1239;">Multipoint Lock Engineering Warning:</b>
  On multipoint doors, <b>a single sensor in the central strike box cannot verify that top and bottom hooks are engaged</b>. Without manually lifting the lever handle, peripheral hooks remain retracted. Announcing "locked" solely based on the central lock cylinder rotation constitutes a dangerous false-positive confirmation.
</div>

<h2 id="sensor-comparison">2. Strike Pocket Sensing Technologies Comparison</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  Below is an engineering comparison of four candidate sensing modalities inside the strike box. Our current engineering hypothesis leans toward: <b>microswitches or resilient spring probes as primary evidence, with pressure films serving only as auxiliary confirmation</b> (all Tier D engineering hypotheses):
</p>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: fully; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Technology</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Physical Principle</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Key Advantages</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Potential Risks</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Bench Test Requirement</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">1. Sealed Microswitch</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Deadbolt depresses a physical lever triggering a snap-action contact</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Sharp electrical threshold; zero quiescent power; immune to RF interference</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Mechanical contact fatigue; sawdust or debris in the pocket may jam the lever</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">100k-cycle endurance test; debris jamming bench trial</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">2. Spring Contact Probes</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Twin resilient pogo pins bridged by the conductive metal deadbolt face</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Ultra-low profile; installs easily in shallow Euro strike boxes</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Oxide film increases contact resistance; painted or powder-coated bolts act as insulators</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Salt-spray corrosion resistance; painted finish compatibility</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">3. Force-Sensing Resistor (FSR)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Polymer thick film whose electrical resistance decreases with compressive force</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Sub-0.5 mm thickness; solid-state with zero mechanical clicking sound</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Light-contact deadbolts may not assert sufficient force; long-term compression drift</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Temperature/humidity resistance drift curve; threshold sensitivity</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">4. Inductive Proximity Sensing</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">High-frequency eddy current damping detects metallic bolt approach</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Zero physical contact or wear; fully impervious to dust and moisture</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Active pulse oscillator consumes higher sleep current; sensitivity varies by metal type</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Coin-cell duty cycle vs. average current bench benchmark</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="resistor-coding">3. Four-State Resistor Coding Principles</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  Using a simple two-wire normally-open circuit between the frame module and the strike sensor creates an engineering vulnerability: a severed wire presents as an infinite open circuit (identical to an unthrown deadbolt), while water ingress causes a zero-ohm bridge (identical to a thrown deadbolt).
</p>
<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">Resistor Coding Design Principles</h3>
  <ul style="font-size: 0.86rem; color: #334155; line-height: 1.7; margin-bottom: 0;">
    <li><b>Architecture:</b> End-of-line series and parallel reference resistors embedded at the strike sensor; microcontroller ADC samples circuit voltage via pull-up resistor.</li>
    <li><b>State 1 (Switch Closed / Bolt Seated):</b> Only series resistor engaged; circuit exhibits baseline resistance R1, reading window 1.</li>
    <li><b>State 2 (Switch Open / Bolt Unseated):</b> Series plus parallel resistors engaged; circuit exhibits R1 + R2, reading window 2.</li>
    <li><b>State 3 (Wire Severed / FPC Cut):</b> Circuit open; resistance approaches infinity; ADC pulled to VCC (Cut-Wire Tamper Alarm).</li>
    <li><b>State 4 (Wire Shorted / Water Bridge):</b> Circuit shorted; resistance approaches zero; ADC grounded (Short-Circuit Fault Alarm).</li>
  </ul>
  <p style="font-size: 0.80rem; color: #64748b; margin-top: 8px; margin-bottom: 0;">
    Note: Exact resistance values are left to hardware design optimization based on ADC noise immunity and microwatt sleep targets.
  </p>
</div>

<h2 id="fpc-validation-plan">4. Flexible Printed Circuit (FPC) Validation Plan</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  Routing sensor signals across the door rebate via an ultra-thin FPC ribbon introduces severe mechanical and environmental stresses. The following test protocols must be performed on bench fixtures (passing thresholds to be determined by physical testing):
</p>

<ol style="font-size: 0.88rem; color: #334155; line-height: 1.7; margin-bottom: 24px;">
  <li><b>Deadbolt Shear &amp; Slamming Impact:</b> Simulate violent door slams and bevel shearing against the FPC edge over 50,000 cycles; measure conductor trace resistance degradation; pass criteria pending bench trials.</li>
  <li><b>Door Clearance Limits:</b> Evaluate pinching resilience when warped door leaves compress the gap down to 1.0 mm (standard European gap is 2.5–4.5 mm); pass criteria pending bench trials.</li>
  <li><b>Environmental Aging:</b> Thermal cycling from -25&deg;C to +60&deg;C to evaluate polyimide (PI) film brittleness and adhesive stability; pass criteria pending bench trials.</li>
  <li><b>Fire Door Assembly Integrity:</b> Assess whether an FPC traversing the rebate impairs intumescent strip expansion per EN 1634-1 fire test protocols; pass criteria pending accredited lab tests.</li>
</ol>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  Related Navigation: <a href="/en/design-guide#branch-3" style="color: #2563eb; text-decoration: underline;">Branch 3: Torque &amp; Kinematics</a> &middot; <a href="/en/retrofit-index" style="color: #2563eb; text-decoration: underline;">Retrofit Master Index</a> &middot; <a href="/en/sources-confidence" style="color: #2563eb; text-decoration: underline;">Data Confidence Framework</a>
</div>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/en/torque-current-estimate" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; Previous Step</a>
  <a href="/en/drive-protection" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">Next: 5. Safety & Compliance &rarr;</a>
</div>
