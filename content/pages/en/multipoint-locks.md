---
title: "Multipoint Locks Kinematics & Retrofit Constraints"
description: "In-depth engineering breakdown of multipoint locks (MPL) on uPVC and composite doors: manual handle lifting kinematics, cylinder-cam deadlocking, weatherstrip resistance, and pending PZ dimension verification."
slug: "multipoint-locks.html"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Retrofit Design Guide
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">MPL-KINEMATICS &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Multipoint Lock Mechanism &middot; Kinematics &amp; Boundaries
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Multipoint Locks (MPL) Kinematics &amp; Retrofit Feasibility</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    Multipoint locks are standard across the UK and Continental Europe on uPVC, thermal-break aluminium, and composite residential doors. This page details their <b>mechanical transmission kinematics</b>, the <b>manual handle lifting constraint</b>, and <b>retrofit actuator boundaries</b>.
  </p>
</div>

<h2 id="handle-lift-kinematics">1. Handle-Lift Kinematics &amp; Fact Card</h2>

<div class="fact-card" style="background: #f8fafc; border-left: 4px solid #0284c7; padding: 16px; border-radius: 4px; margin-bottom: 20px;">
  <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
    <span style="font-family: monospace; font-weight: 700; font-size: 0.85rem; color: #0369a1;">fact-mpl-handle-lift-prerequisite</span>
    <span style="background: #e0f2fe; color: #0369a1; font-size: 0.75rem; font-weight: 700; padding: 2px 8px; border-radius: 4px;">Tier A (Authoritative Standard / Physical Bound)</span>
  </div>
  <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 4px;">Manual Handle Lifting Prerequisite for Multipoint Locks</div>
  <div style="font-size: 0.85rem; color: #334155; margin-bottom: 8px;">
    <b>Physical Constraint:</b> Typical retrofit actuators (e.g. Nuki, Tedee, Danalock) only rotate the cylinder cam and cannot produce the massive torque (15&ndash;30 N&middot;m) needed to throw top and bottom hooks against compression gaskets. The user must manually lift the lever (~45&deg;) to engage rods before the motor turns the cam to deadlock the gearbox.
  </div>
  <div style="font-size: 0.80rem; color: #64748b;">
    <b>Source:</b> Cited from Source Card <a href="/en/sources/src-en-12209" style="color: #2563eb; text-decoration: underline;">src-en-12209 (EN 12209 Building Hardware Standard)</a>
  </div>
</div>

<div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.1rem; color: #0f172a;">Kinematic Sequence Diagram</h3>
  <!-- Multipoint Kinematic Sequence SVG Flowchart (P3) -->
<div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 20px; margin-bottom: 20px; text-align: center;">
  <svg viewBox="0 0 760 140" style="max-width: 100%; height: auto;" xmlns="http://www.w3.org/2000/svg">
    <title>Multipoint Lock Kinematic Sequence Flowchart</title>
    <desc>Five-stage operational sequence for multipoint locks: door closure, manual handle lift, motor rotation, deadbolt extension, and multi-sensor state confirmation.</desc>
    <!-- Step 1 -->
    <rect x="10" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="75" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">Step 1</text>
    <text x="75" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">Door Closure</text>
    <line x1="140" y1="65" x2="160" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- Step 2 -->
    <rect x="160" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="225" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">Step 2</text>
    <text x="225" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">Manual Lift</text>
    <line x1="290" y1="65" x2="310" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- Step 3 -->
    <rect x="310" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="375" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">Step 3</text>
    <text x="375" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">Motor Turn</text>
    <line x1="440" y1="65" x2="460" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- Step 4 -->
    <rect x="460" y="30" width="130" height="70" rx="6" fill="#f8fafc" stroke="#64748b" stroke-width="1.5"/>
    <text x="525" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#0f172a">Step 4</text>
    <text x="525" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">Bolt Extension</text>
    <line x1="590" y1="65" x2="610" y2="65" stroke="#0284c7" stroke-width="2"/>
    <!-- Step 5 -->
    <rect x="610" y="30" width="140" height="70" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
    <text x="680" y="60" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="700" fill="#1e40af">Step 5</text>
    <text x="680" y="80" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#1e40af">Multi-Sensor Check</text>
  </svg>
</div>

<div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 14px 18px; margin-bottom: 24px;">
  <h4 style="margin: 0 0 10px; font-size: 0.95rem; color: #0f172a;">Multipoint Operational Sequence Neutral Guide</h4>
  <ol style="margin: 0; padding-left: 20px; font-size: 0.88rem; color: #334155; line-height: 1.7;">
    <li><b>Door Closure:</b> Latch engages strike plate to align leaf.</li>
    <li><b>Manual Handle Lift:</b> Human work throws secondary rollers/hooks along the door edge.</li>
    <li><b>Motor Drive:</b> Smart actuator turns cylinder cam, blocking transmission rods from reversing.</li>
    <li><b>Deadbolt Extension:</b> Central deadbolt penetrates frame strike pocket.</li>
    <li><b>Multi-Sensor State Assertion:</b> Secure locking assertion requires multiple sensor inputs; <b>a single strike sensor cannot verify that auxiliary locking points are fully engaged</b>.</li>
  </ol>
</div>
  <p style="font-size: 0.88rem; color: #475569; margin-top: 12px; line-height: 1.6;">
    <b>Critical Engineering Note:</b> The central latch entering the strike does not indicate that peripheral hooks are seated. Attempting to turn the smart lock motor without lifting the lever will stall the motor against the unengaged locking gates.
  </p>
</div>

<h2 id="pz-pending-note">2. UK Multipoint PZ Centre Distance (Pending Field Verification)</h2>

<div class="fact-card" style="background: #fffbeb; border-left: 4px solid #d97706; padding: 16px; border-radius: 4px; margin-bottom: 20px;">
  <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
    <span style="font-family: monospace; font-weight: 700; font-size: 0.85rem; color: #b45309;">fact-pz-multipoint-uk-pending</span>
    <span style="background: #fef3c7; color: #b45309; font-size: 0.75rem; font-weight: 700; padding: 2px 8px; border-radius: 4px;">Tier E (Unacquired / Pending Field Check)</span>
  </div>
  <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 4px;">UK Multipoint PZ Dimension Verification Status</div>
  <div style="font-size: 0.85rem; color: #334155; margin-bottom: 8px;">
    <b>Status Note:</b> While industry experience indicates 92 mm PZ is the dominant standard on British composite doors (ERA, Yale, Fullex), 68 mm, 70 mm, and twin-spindle (92/62 mm) variants remain active. Strict adherence to our empirical policy marks exact distributions as pending physical sample measurements.
  </div>
  <div style="font-size: 0.80rem; color: #64748b;">
    <b>Source:</b> Cited from Source Card <a href="/en/sources/src-field-measurement" style="color: #2563eb; text-decoration: underline;">src-field-measurement (Field Measurement Protocol)</a>
  </div>
</div>

<h2 id="unacquired-items">3. Unacquired Specifications Pending Community Input</h2>
<p style="font-size: 0.90rem; color: #475569; line-height: 1.6;">
  The following engineering parameters currently lack authoritative public citations and are marked as <b>pending field verification</b>:
</p>
<ul style="font-size: 0.88rem; color: #334155; line-height: 1.7;">
  <li><b>UK twin spindle (92/62 mm PZ) gearbox distribution:</b> Pending field survey.</li>
  <li><b>Binding friction peak torque on sagging uPVC frames:</b> Pending empirical dynamometer logs.</li>
  <li><b>Auto-firing multipoint trigger release force:</b> Pending lab measurements.</li>
</ul>

<div style="margin-top: 24px; padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  Related Navigation: <a href="/en/design-guide#branch-1" style="color: #2563eb; text-decoration: underline;">Branch 1: Identification &amp; Kinematics</a> &middot; <a href="/en/retrofit-index" style="color: #2563eb; text-decoration: underline;">Retrofit Architecture Tree</a> &middot; <a href="/en/sources-confidence" style="color: #2563eb; text-decoration: underline;">Data Confidence Framework</a>
</div>
