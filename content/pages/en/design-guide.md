---
title: "Smart Lock Hardware Engineering Design Guide & Technical Assumptions"
description: "A 10-second executive reference guide for hardware engineers: lock taxonomy, essential measurements, torque benchmarks, electromechanical assumptions, and European compliance readiness."
layout: "default"
lang: "en"
---

<div class="entry-page-intro">
  <div class="entry-page-purpose">📌 Purpose: Hardware and mechanical engineering guide providing design decisions, technical assumptions, and compliance principles.</div>
  <ul class="entry-page-benefits">
    <li>Mechanical taxonomy: Classification of 6 lock mechanisms and retrofit feasibility tiers</li>
    <li>Critical tolerances: Essential design datums for spindles, cylinder projections, and door gaps</li>
    <li>Electromechanical modeling: Baseline torque profiles, powertrain sizing, and battery specs</li>
    <li>Compliance &amp; safety: Conform to European regulatory directives and emergency egress codes, implementing motor drive protection</li>
  </ul>
  <div class="entry-page-nav-actions">
    <a class="btn btn-primary" href="/en/torque-current-estimate">Next Step: Torque &amp; Current Estimation &rarr;</a>
    <a class="back-home-link" href="/en/">&larr; Return to Homepage</a>
  </div>
</div>

<div class="design-guide-container" style="max-width: 960px; margin: 0 auto; line-height: 1.6; color: #1e293b;">

  <div class="hero-summary" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
    <h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">⏱️ 10-Second Executive Summary for Hardware Engineers</h2>
    <p style="margin: 0; font-size: 0.90rem; color: #334155;">
      Retrofit smart locks are <b>not</b> "one-size-fits-all". Safe deployment requires <b>verifying dual-clutch emergency key override</b>, <b>distinguishing single-point from lift-to-lock multipoint systems</b>, and <b>validating adapter clearances</b>. This page establishes 5 engineering branches to align kinematics, power budgets, and regulatory assumptions.
    </p>
  </div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">Step 1 of 7 (R&D Pipeline)</span>
  <a href="/en/site-map" style="color: #cbd5e1; text-decoration: underline;">View Full Pipeline &rarr;</a>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  [Key Takeaway]: Establish retrofit feasibility rules across Euro, US, and Japanese locks while avoiding non-retrofit fire and egress exclusions.
</div>

  <!-- Branch 1: Identify Lock -->
  <section class="guide-branch" id="branch-1" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      <div style="margin-bottom:12px;"><a href="/en/competitors" style="color:#2563eb; text-decoration:underline; font-weight:700;">⚡ Benchmark Pioneers: See how Nuki, Tedee, Danalock, and Yale adapt to door locks &rarr;</a></div>
1. Identify the Lock: 3 Main Categories + 1 Special Exclusion Row
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>Conclusion:</b> Retrofit feasibility begins with mechanical kinematics. Standard euro single-point locks drive via thumbturn clamps; multipoint systems strictly require manual handle lifting before locking; non-euro cylinders require specific adapters; specialty mechanisms and emergency exits are excluded from direct retrofits.
    </p>
    
    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: fully; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Category</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Representative Benchmark</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Kinematic Drive Characteristics</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Retrofit Readiness &amp; Architecture</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">A. Euro Cylinder + Single Mortise</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18251 / 18252 (17x33mm profile)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">360°/720° cam rotation throws deadbolt; no handle lift needed</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Supported natively; motor-on-thumbturn or integrated cylinder</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">B. Multipoint Locking (MPL)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">uPVC / Composite doors (Winkhaus, FUHR) <a href="/en/multipoint-locks" target="_blank" rel="noopener noreferrer" aria-label="opens in a new tab" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Manual handle lift mandatory; central deadbolt throw does not mean all hooks engaged</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #854d0e;">Conditional; motor only deadlocks cam after human handle lift</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">C. Non-Euro Cylinders</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Nordic Oval, Swiss RZ 22mm, UK Oval</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Distinct cross-sections &amp; screw fixing; flat tailpiece drive</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Supported with dedicated adapter baseplates &amp; couplers</td>
          </tr>
          <tr style="background: #fef2f2;">
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600; color: #991b1b;">Special Exclusion (Unsupported)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #991b1b;">UK 5-lever mortice, Rim nightlatches, Auto-multipoints, Panic/Fire doors</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #991b1b;">Keyhole-only levers, heavy snap-back springs, high-resistance auto hooks, life safety codes</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #991b1b; font-weight: 600;">Unsupported; direct retrofit not supported; requires independent engineering review</td>
          </tr>
        </tbody>
      </table>
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">Engineering Deep-Dive: MPL Jamming Risks &amp; Panic Hardware Directives</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        <ul>
          <li><b>Multipoint Incomplete Engagement Risk:</b> If occupants do not lift the door lever completely, peripheral hooks or roller cams fail to enter their frame strike keeps. Driving the cylinder cam prematurely causes mechanical binding and motor stall, or locks the centre deadbolt while auxiliary points remain unengaged.</li>
          <li><b>Life Safety Codes (EN 179 / EN 1125 / EN 1634-1):</b> European emergency exit routes mandate single-motion mechanical egress without keys. Retrofit actuators clamping internal thumbturns or levers must never impede emergency egress action or add excessive damping that prevents overhead door closers from achieving positive latching.</li>
        </ul>
      </div>
    </details>
  </section>

  <!-- Branch 2: Measure 5 Numbers -->
  <section class="guide-branch" id="branch-2" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      2. Measure 5 Numbers: Critical Dimensional Benchmarks
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>Conclusion:</b> Common failure causes include geometric interference and angular eccentricity. 5 physical dimensions must be verified prior to dispatch. European strike box pocket depth remains unacquired in official literature and must be measured on site.
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: fully; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Parameter</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Nominal Range / Definition</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Tolerance &amp; Mechanical Hazard</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Source Reliability</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">1. Cylinder Half-Lengths (A / B)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Measured from M5 center screw: Interior A + Exterior B (e.g., 30/30, 35/45 mm)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Interior projection must be at least 3mm (clamping) or up to 1mm (adhesive)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #15803d; font-weight: 600;">Official Spec (DIN 18252)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">2. Thumbturn Diameter &amp; Projection</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Outer diameter 28-34 mm; projection depth typically 18-28 mm</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Adapter collet must clamp outer rim securely without radial slippage</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #0284c7; font-weight: 600;">Official Spec (OEM Verified)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">3. Backset &amp; Centre Distance (PZ)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Backset 35/45/55/65 mm; PZ 72/92 mm (UK multipoints unacquired, field measurement required)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Narrow backsets (&lt;40mm) risk actuator collision against door frame rebates</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">Official Spec (DIN) / Field Pending</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">4. Strike Pocket Depth &amp; Bolt Face</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">European strike pocket depth <b>unacquired, field measurement required</b>; deadbolt face 10-12 mm</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Insufficient pocket depth causes deadbolt bottoming-out and incomplete throw</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309; font-weight: 600;">Unacquired (Field Check)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">5. Door-to-Frame Clearance Gap</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Nominal operating gap 2.5-4.5 mm</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Tight gaps or door sag result in severe bolt-strike friction</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #15803d; font-weight: 600;">Official Spec (Industry Standard)</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div style="font-size: 0.85rem; color: #1d4ed8; margin-bottom: 8px;">
      Field Measurement Tools: Download and print our <a href="/en/measure" target="_blank" rel="noopener noreferrer" aria-label="opens in a new tab" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a> and <a href="/assets/templates/lock_measurement_template.csv" target="_blank" rel="noopener noreferrer" aria-label="opens in a new tab" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a>.
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">Measurement Deep-Dive: Mitigating Narrow Backset Frame Collisions</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        When backset is 35 mm or narrower (frequent in Southern European thermally broken aluminum patio doors), smart lock actuators (typically 55-60 mm in width) will overhang beyond the door edge into the frame jamb rebate. The door will fail to close. Narrow-chassis actuators or offset mounting plates are mandatory.
      </div>
    </details>
  </section>

  <!-- Branch 3: Required Torque -->
  <section class="guide-branch" id="branch-3" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      3. Required Torque: Standards, Published Literature &amp; Diagnostic Protocol
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>Conclusion:</b> Operating torque for compliant locks spans 1.2 to 2.0 N·m. On aged, warped, or binding doors, frictional resistance escalates non-linearly (empirical academic data unacquired). Motors must never resort to brute-force overdrive; technicians must follow the 4-step locksmith diagnostic protocol.
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: fully; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Torque Reference / Context</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Typical Value (N·m)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Engineering Significance &amp; Constraints</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Source &amp; Confidence</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">EN 12209 Max Key Operating Torque</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Up to 1.5 N·m</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Standard upper bound for compliant mortise locks (min key strength 2.5 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Official Spec (EN 12209 Summary)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Nuki Official Rated Torque</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2.0 N·m <a href="/en/tedee-2022-smart-locks-compared#tedee-matrix" target="_blank" rel="noopener noreferrer" aria-label="opens in a new tab" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">European market benchmark; accommodates moderate seal friction and double throws</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Official Spec (Nuki Official Spec)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Tedee 2022 Literature Comparison</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">At least 1.2 N·m (Tedee claims up to 1.5 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Evaluated Tedee, Nuki, Danalock, and Yale Linus</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Secondary Ref (Tedee Teardown Article)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Tedee GO2 Official Rating</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.6 N·m <a href="/en/tedee-2022-smart-locks-compared#tedee-matrix" target="_blank" rel="noopener noreferrer" aria-label="opens in a new tab" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Dry-cell powered dedicated euro thumbturn retrofit unit</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Official Spec (Tedee Official Spec)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Motor Supplier Engineering Blog</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Latch 0.3-0.6; Deadbolt 0.8-1.5 N·m</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Higher under misalignment; preliminary sizing estimation only</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #ca8a04;">Secondary Ref (Vendor Blog)</td>
          </tr>
          <tr style="background: #fffbeb;">
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Aged / Warped Door Jamming Torque</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">Unacquired (field validation pending)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Highly variable based on thermal warping and sag; no public scholarly dataset</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309; font-weight: 600;">Unacquired (Field Check)</td>
          </tr>
        </tbody>
      </table>
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">Locksmith 4-Step Diagnostic Protocol</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        <ol style="margin: 0; padding-left: 18px;">
          <li><b>Door-Ajar Free Turn Test:</b> Turn the physical key with the door wide open. If smooth (torque &lt;= 0.3 N·m), the lock case and cylinder are healthy, proving that resistance stems from the frame interface. If stiff while open, the cylinder or mortise gears are internally defective.</li>
          <li><b>Door-Closed Baseline Comparison:</b> Close the door and throw the bolt. If turning becomes stiff or requires pushing/pulling the door slab, the cause is either weatherstrip over-compression or latch/deadbolt strike misalignment.</li>
          <li><b>Color Transfer Marking:</b> Apply chalk or dry-erase marker across the deadbolt and latch bevel. Cycle the lock once. Examine the frame strike plate markings to immediately pinpoint whether binding occurs at the top (door sag) or lateral edge.</li>
          <li><b>Hinge Tightening &amp; Strike Cam Tuning:</b> Tighten top hinge screws to correct slab sag. Adjust eccentric hex cams on multipoint strike boxes to loosen compression by 1.0 to 1.5 mm, cutting seal friction by up to 40%.</li>
        </ol>
      </div>
    </details>
  </section>

  <!-- Branch 4: Engineering Assumptions -->
  <section class="guide-branch" id="branch-4" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      4. Engineering Assumptions: Kinematics, Electrical &amp; Control Architecture
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>Conclusion:</b> Assuming a 1S lithium power source (3.7 V nominal), 35% total powertrain efficiency, and target output speed of 10 rpm (~6 seconds per revolution). Mechanical power follows P = &tau; × &omega;. Kelvin current sensing and hardware latching are mandatory to avoid motor burnouts under door jams.
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: fully; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Condition / Target Torque</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Output Speed (rpm)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Mechanical Power (W)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">3.7V / eta=35% Current Est.</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Gear Ratio Logic &amp; Confidence</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Euro Base Single Mortise (1.2 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 rpm (~6s/rev)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.26 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534;">approx 0.97 A</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Ratio = Loaded speed / 10 rpm | <b style="color: #d97706;">Engineering Hypothesis</b></td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Standard Euro Enhanced (1.5 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 rpm (~6s/rev)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.57 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534;">approx 1.21 A</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Single / smooth MPL balance | <b style="color: #d97706;">Engineering Hypothesis</b></td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">High-Torque Resistant (2.0 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 rpm (~6s/rev)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2.09 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #854d0e;">approx 1.62 A</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Cell impedance &lt;120mOmega | <b style="color: #d97706;">Engineering Hypothesis</b></td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">High-Speed Operation (1.5 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">20 rpm (~3s/rev)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">3.14 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #dc2626;">approx 2.43 A</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Discharge rate &gt;= 2C | <b style="color: #d97706;">Engineering Hypothesis</b></td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Heavy Multipoint Low Speed (3.0 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">5 rpm (~12s/rev)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.57 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534;">approx 1.21 A</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Reduction ratio (250:1+) | <b style="color: #d97706;">Engineering Hypothesis</b></td>
          </tr>
        </tbody>
      </table>
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">Circuitry Safeguards &amp; Anti-Jamming Logic</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        <ul>
          <li><b>Motor Sizing &amp; Voltage Rating:</b> Avoid adapting off-the-shelf 6V/12V industrial gearmotors to a 1S lithium supply. Low-impedance coreless or high-torque brushed DC motors engineered for 3.0V to 4.2V operation are essential.</li>
          <li><b>Kelvin Sensing &amp; Hardware Fault Latching:</b> Lay out low-side H-bridge shunt resistors with 4-wire Kelvin sensing to reject ground-plane common-mode spikes. Overcurrent protection must trip hardware latch circuits (&lt;500ms trip point) independently of firmware ADC loops to prevent coil burnout.</li>
          <li><b>Output-Shaft Magnetic Absolute Encoder:</b> Place magnetic encoder rings directly on the <b>final output shaft</b> rather than relying on motor-side hall sensors. This reliably detects final-stage gear stripping, setscrew loosening, or collet slip.</li>
          <li><b>Misalignment Jam Detection:</b> Contrast open vs. closed current signatures. If current surges prematurely when closing but runs smoothly when open, firmware must immediately declare <b>"Door Misalignment Jam" and retract</b>. Do not increase PWM duty cycle blindly; never mislearn a stall position as a successful lock throw.</li>
        </ul>
      </div>
    </details>
  </section>

  <!-- Branch 5: Compliance -->
  <section class="guide-branch" id="branch-5" style="margin-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      5. Compliance &amp; Certification Roadmap (European Market Access)
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>Conclusion:</b> European wireless compliance faces mandatory cybersecurity enforcement; replaceable battery mandates take effect in 2027; pre-certified RF modules reduce entry costs, but RED directives offer no full modular exemption.
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: fully; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Standard / Directive</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Mandatory Enforcement Date</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Core Hardware Requirement</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Legal &amp; Engineering Status</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">RED + EN 18031 (Cybersecurity)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">August 2025 onwards</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">IoT wireless cybersecurity, personal data protection, and fraud defense</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Mandatory for CE mark</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">EU CRA (Cyber Resilience Act) Class I</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Reporting from 2026-09-11; full enforcement 2027-12-11</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Vulnerability lifecycle management, software SBOM, 24-hour incident notification</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Mandatory EU regulation</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">EU Battery Regulation (Removability)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">February 18, 2027</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Portable batteries must be removable and replaceable by end users using basic tools</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Chassis must incorporate accessible battery door</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Battery Safety &amp; Transport</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Long-standing requirement</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">UN 38.3 lithium transport safety, IEC 62133-2 secondary cells &amp; battery packs</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">Mandatory baseline</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Matter Ecosystem Pathway</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Ecosystem requirement</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Matter-over-Thread devices require prerequisite Thread interoperability certification</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #1d4ed8;">CSA Alliance specification</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">EN 16867 Mechatronic Cylinders</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Voluntary standard <a href="/en/retrofit-index#s7" target="_blank" rel="noopener noreferrer" aria-label="opens in a new tab" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Mechatronic cylinder durability, physical attack resistance, and credential security</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #475569;">Voluntary benchmark</td>
          </tr>
        </tbody>
      </table>
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">Pre-Certified RF Modules vs. Discrete Chip-Down Economics (Planning Reference)</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        <ul>
          <li><b>RED Legal Reality:</b> Unlike North American FCC/ISED modular approvals, the EU Radio Equipment Directive (RED) provides <b>no direct modular pass-through</b>. The final end-product manufacturer remains legally liable for compliance. Pre-certified module test reports serve only as supporting technical file evidence; full-chassis EMC (EN 301 489) and safety (EN 62368-1) remain mandatory.</li>
          <li><b>North American Certification Cost Comparison (planning-level from test lab blogs):</b>
            <ul>
              <li>Pre-certified RF module route: approx 5,000 to 15,000 USD, 3-5 week turnaround.</li>
              <li>Discrete on-board RF antenna route: approx 25,000 to 75,000+ USD, 8-14+ week testing cycle.</li>
            </ul>
          </li>
          <li><b>Partner Ecosystem:</b> Hardware programs interface with accredited test houses, third-party security evaluators, and semiconductor protocol stacks.</li>
        </ul>
      </div>
    </details>
  </section>

</div>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/en/competitors" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; Previous Step</a>
  <a href="/en/dimension-reference" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">Next: 2. Dimension Specs &rarr;</a>
</div>
