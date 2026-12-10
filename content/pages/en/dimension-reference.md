---
title: "Smart Lock Retrofit Critical Dimensions Engineering Benchmark"
description: "Reference guide for critical physical dimensions in smart lock retrofits: distinguishing standardized fixed parameters from door-dependent variable measurements across Euro cylinders, mortise cases (PZ), multipoint gearboxes, and strike clearances."
slug: "dimension-reference.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Retrofit Design Guide
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">DIMENSION-BENCHMARK &middot; CC BY 4.0</span>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  [Key Takeaway]: Verify cylinder projection, backset PZ, and frame rebate clearances to prevent frame strikes and handle clashes.
</div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">Step 2 of 7 (R&D Pipeline)</span>
  <a href="/en/site-map" style="color: #cbd5e1; text-decoration: underline;">View Full Pipeline &rarr;</a>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Hardware Engineering Answers &middot; Quick Lookup
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Critical Physical Dimensions Engineering Reference Table</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    When engineering retrofit smart locks, <b>not every dimension requires manual field measurement with calipers</b>. Standardized industrial profiles can be looked up directly; only variables that differ door-by-door require on-site measurement. For measuring techniques, see <a href="/en/measure" style="color: #38bdf8; text-decoration: underline;">Measurement Guide &rarr;</a>.
  </p>
</div>

<!-- Must-Measure Callout -->
<div style="background: #fffbeb; border: 1.5px solid #f59e0b; border-radius: 8px; padding: 18px 20px; margin-bottom: 28px;">
  <h2 style="margin: 0 0 10px; font-size: 1.1rem; color: #92400e; font-weight: 700;">
    &empty; Mandatory On-Site Measurement Checklist (Do Not Assume from Tables)
  </h2>
  <ul style="margin: 0; padding-left: 20px; font-size: 0.88rem; color: #78350f; line-height: 1.7;">
    <li><b>Cylinder Half-Lengths (A / B):</b> Varies with leaf thickness and escutcheon projection. Must be measured from the M5 fixing screw center to inner and outer faces (e.g. 30/30, 35/45 mm).</li>
    <li><b>Actual Backset (Dornma&szlig;):</b> While 55/60/65 mm are common, narrow-stile profile doors feature 35/40/45 mm backsets where motor bodies may hit the frame rebate. Mandatory on-site check.</li>
    <li><b>Net Door Thickness &amp; Handle Plate Relief:</b> Dictates clamp bolt lengths and thumbturn socket axial travel.</li>
    <li><b>Strike Pocket Depth:</b> Lacks standardized public definition; debris accumulation or shallow chisel depth causes deadbolts to bottom out, causing false-lock errors. Must measure with a depth gauge.</li>
    <li><b>Door-to-Frame Clearance Gap:</b> Door sagging or compressed weatherstrips increase bolt friction; must confirm clearance falls within 2.5–4.5 mm.</li>
    <li><b>Unbranded / Non-Standard Locks:</b> For mortise locks without manufacturer stampings, complete teardown measurement is mandatory.</li>
  </ul>
</div>

<!-- Section 1: Euro Cylinder -->
<h2 id="euro-cylinder">1. Euro Profile Cylinder Dimensions</h2>
<p style="font-size: 0.88rem; color: #475569; margin-bottom: 12px;">
  Governed by DIN 18252 and EN 1303; profile geometry is globally standardized, while half-lengths vary per door.
</p>

<!-- SVG Diagram 1: Cylinder A/B Dimension Annotation -->
<div style="text-align: center; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px; margin-bottom: 16px;">
  <svg viewBox="0 0 600 200" style="max-width: 100%; height: auto;" xmlns="http://www.w3.org/2000/svg">
    <title>Euro Profile Cylinder A/B Half-Length Annotation Diagram</title>
    <desc>Illustrates cylinder half-length dimensions A and B measured from fixing screw centerline with 35/35mm example</desc>
    <rect x="150" y="50" width="300" height="70" rx="10" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
    <rect x="285" y="45" width="30" height="80" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>
    <circle cx="300" cy="100" r="6" fill="#0f172a"/>
    <line x1="300" y1="20" x2="300" y2="170" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4"/>
    <line x1="150" y1="35" x2="295" y2="35" stroke="#0284c7" stroke-width="2"/>
    <line x1="150" y1="25" x2="150" y2="45" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="295" y1="25" x2="295" y2="45" stroke="#0284c7" stroke-width="1.5"/>
    <text x="210" y="30" font-family="sans-serif" font-size="12" font-weight="700" fill="#0284c7">Length A (e.g. 35mm)</text>
    <line x1="305" y1="35" x2="450" y2="35" stroke="#0284c7" stroke-width="2"/>
    <line x1="305" y1="25" x2="305" y2="45" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="450" y1="25" x2="450" y2="45" stroke="#0284c7" stroke-width="1.5"/>
    <text x="360" y="30" font-family="sans-serif" font-size="12" font-weight="700" fill="#0284c7">Length B (e.g. 35mm)</text>
    <text x="300" y="160" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#475569">M5 Screw Hole (Center Datum) &middot; Profile 17x33mm &middot; Example 35/35mm for illustration only, not recommendation</text>
  </svg>
</div>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Parameter</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Mainstream Engineering Value</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Varies by Door?</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Engineering Action</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Confidence Tier</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Source &amp; Citation</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Teardrop Profile Cross-Section</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Height 33 mm &middot; Top width 17 mm &middot; Waist 10 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">No (Globally Fixed)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">Look up directly</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence A (Standard Text)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/sources/src-din-18252" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">DIN 18252 Source &rarr;</a></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Cylinder Half-Lengths (A / B)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Min 27.5 mm; 5 mm increments from 30 mm; overall 60&ndash;95 mm typical</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Yes (Door dependent)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Measure on-site</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B (Requires Text Check)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/measure#3-cylinder-length" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Measuring Half-Lengths &rarr;</a></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Internal Projection (Clamp Height)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Clamp bracket requires &ge; 3.0 mm; adhesive plate requires &le; 1.0 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Yes (Door dependent)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Measure on-site</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B (Manufacturer Spec)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/sources/src-nuki-spec" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Nuki Source &rarr;</a></td>
      </tr>
    </tbody>
  </table>
</div>

<!-- Section 2: Euro Mortise -->
<h2 id="euro-mortise">2. Euro Mortise Case Dimensions (DIN 18251)</h2>

<!-- SVG Diagram 2: Mortise Case Annotations -->
<div style="text-align: center; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px; margin-bottom: 16px;">
  <svg viewBox="0 0 600 220" style="max-width: 100%; height: auto;" xmlns="http://www.w3.org/2000/svg">
    <title>Euro Mortise Case Backset, PZ Distance and Faceplate Dimensions</title>
    <desc>Annotates spindle square, 72mm PZ centre distance, 55mm backset, and faceplate width</desc>
    <rect x="200" y="30" width="160" height="150" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
    <rect x="180" y="15" width="20" height="180" fill="#94a3b8" stroke="#0f172a" stroke-width="2"/>
    <text x="170" y="105" text-anchor="middle" transform="rotate(-90 170 105)" font-family="sans-serif" font-size="11" font-weight="700" fill="#0f172a">Width 20/24mm</text>
    <rect x="251" y="55" width="16" height="16" fill="#0f172a"/>
    <text x="275" y="68" font-family="sans-serif" font-size="11" fill="#334155">Spindle 8x8mm</text>
    <circle cx="259" cy="135" r="8" fill="#0f172a"/>
    <line x1="200" y1="45" x2="259" y2="45" stroke="#0284c7" stroke-width="2"/>
    <line x1="200" y1="35" x2="200" y2="55" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="259" y1="35" x2="259" y2="55" stroke="#0284c7" stroke-width="1.5"/>
    <text x="210" y="40" font-family="sans-serif" font-size="11" font-weight="700" fill="#0284c7">Backset 55mm</text>
    <line x1="240" y1="63" x2="240" y2="135" stroke="#dc2626" stroke-width="2"/>
    <line x1="230" y1="63" x2="250" y2="63" stroke="#dc2626" stroke-width="1.5"/>
    <line x1="230" y1="135" x2="250" y2="135" stroke="#dc2626" stroke-width="1.5"/>
    <text x="185" y="105" font-family="sans-serif" font-size="11" font-weight="700" fill="#dc2626">PZ 72mm</text>
    <text x="420" y="80" font-family="sans-serif" font-size="12" fill="#334155">Standard Timber Mortise Case:</text>
    <text x="420" y="102" font-family="sans-serif" font-size="11" fill="#64748b">&bull; Spindle to cylinder PZ: 72mm</text>
    <text x="420" y="122" font-family="sans-serif" font-size="11" fill="#64748b">&bull; Common Backset: 55/65mm</text>
    <text x="420" y="142" font-family="sans-serif" font-size="11" fill="#64748b">&bull; Forend length: ~235mm</text>
  </svg>
</div>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Parameter</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Mainstream Engineering Value</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Varies by Door?</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Engineering Action</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Confidence Tier</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Source &amp; Citation</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Spindle Square Size</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">8.0 &times; 8.0 mm (Residential); French NF has 7mm; commercial has 9mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">No (Regional Standard)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">Look up directly (carry sleeve adapters)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B (Requires Text Check)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18251 Mortise Specification</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Centre Distance (PZ)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">72 mm typical (interior/standard); 92 mm on security doors</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">No (Discrete Tiers)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Check marking plate</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence C (Retail Catalog Spec)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">European Retail Hardware Guides</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Backset (Dornma&szlig;)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">55, 60, 65, 80 mm; narrow-stile doors 35/40/45 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Yes (Door dependent)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Measure on-site</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B (Requires Text Check)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18251 Series</td>
      </tr>
    </tbody>
  </table>
</div>

<!-- Section 3: Multipoint -->
<h2 id="multipoint">3. Multipoint Lock Gearbox Dimensions</h2>
<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Parameter</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Mainstream Engineering Value</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Varies by Door?</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Engineering Action</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Confidence Tier</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Source &amp; Citation</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">UK Multipoint PZ Dimension</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">92 mm dominant in retail; twin-spindle has 92/62 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">No (Retail Common Spec)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">Secondary ref, measure on-site</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence C (Market Spec / Field Check)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">UK Retail Multipoint Gearbox Catalogs</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">UK Multipoint Gearbox Backset</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">35 mm or 45 mm typical</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Yes (Extrusion dependent)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Measure on-site</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence C (Market Spec / Field Check)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">ERA / Yale / Fullex Retail Dimensions</td>
      </tr>
    </tbody>
  </table>
</div>

<!-- Section 4: Non-Euro -->
<h2 id="non-euro">4. Non-Euro Cylinder Profiles (Nordic / Swiss / UK Oval)</h2>
<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Profile System</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Geometry &amp; Cross-Section</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Fixing &amp; Mounting Interface</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Engineering Action</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Confidence Tier</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Citation</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Nordic Oval (ASSA Scandinavian)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Long axis ~30 mm flat oval</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Twin through-bolts clamping from interior</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">Order dedicated adapter plate</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B (Requires Text Check)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/sources/src-ss-312" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Sold Secure SS 312 &rarr;</a></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Swiss Round Cylinder (RZ)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Diameter &Oslash; 22 mm with bottom ridge</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Side clamping screw; Swiss 78mm PZ case</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">Order dedicated 22mm clamp collar</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B (Manufacturer Drawing)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">ASSA ABLOY Swiss Blueprint</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">UK Oval Cylinder</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Symmetric flat oval; 70 mm (35/35) typical</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Side screw; often inside multipoint gearbox</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">Measure length and PZ on-site</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence C (Locksmith Catalog)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">UK Master Locksmith Catalogs</td>
      </tr>
    </tbody>
  </table>
</div>

<!-- Section 5: Strike Clearance -->
<h2 id="strike-box">5. Strike Pocket &amp; Door Rebate Clearances</h2>
<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Parameter</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Nominal Baseline Range</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Varies by Door?</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Engineering Action</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Confidence Tier</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Source Status</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Strike Pocket Cavity Depth</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Deadbolt full throw requires &ge; 20–22 mm relief</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Yes (Carpentry dependent)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">Unacquired, measure on-site</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309; font-weight: 600;">Confidence E (Unacquired / Field Check)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/sources/src-field-measurement" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Field Measurement Protocol &rarr;</a></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Door-to-Frame Clearance Gap</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Standard requires 2.5–4.5 mm; weathered doors sag below 1.5 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Yes (Thermal &amp; sag dependent)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">Measure with feeler gauge</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Confidence B (Requires Text Check)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18251 Fit Tolerances</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  Related Navigation: <a href="/en/measure" style="color: #2563eb; text-decoration: underline;">Measurement Guide</a> &middot; <a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline;">Branch 2: Geometry &amp; Tolerances</a> &middot; <a href="/en/retrofit-index" style="color: #2563eb; text-decoration: underline;">Retrofit Master Index</a>
</div>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/en/design-guide" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; Previous Step</a>
  <a href="/en/torque-current-estimate" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">Next: 3. Torque & Current &rarr;</a>
</div>
