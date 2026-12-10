---
title: "August Wi-Fi Smart Lock Engineering Teardown"
description: "In-depth engineering analysis of North American Deadbolt retrofit pioneer August Wi-Fi Smart Lock (4th Gen): kinematics, tailpiece adapters, and RF power budgeting."
slug: "competitors-august-wifi.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/competitors" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← Back to Competitors Benchmark
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">COMPETITORS · AUGUST</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    North America Deadbolt Benchmark
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">August Wi-Fi Smart Lock (4th Gen) Teardown</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    August created the category for retrofit smart deadbolts in North America. The 4th Generation achieves a 45% volume reduction while integrating 2.4GHz Wi-Fi directly into the cylindrical knob body.
  </p>
</div>

<div class="key-takeaways" style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 6px; padding: 12px 16px; margin-bottom: 24px; font-size: 0.88rem; line-height: 1.6; color: #334155;">
  <b>Key Takeaway:</b> August 4th Gen fits within ⌀72 x 54 mm via high-precision planetary reduction and 2x CR123A cells, using 3 color-coded wing adapters to fit Schlage, Kwikset, and Baldwin flat tailpieces.
</div>


<div class="competitor-photo-card" style="margin: 1.5rem 0; text-align: center; background: #ffffff; padding: 1rem; border: 1px solid #e2e8f0; border-radius: 8px;">
  <img src="/assets/competitors/photos/august-wifi-front.webp" alt="August Wi-Fi Smart Lock Product Photo" style="max-height: 280px; width: auto; object-fit: contain; border-radius: 4px;" />
  <div style="font-size: 0.8rem; color: #64748b; margin-top: 8px;">Photo: August Wi-Fi (Source: Newegg Distributor, License unverified)</div>
</div>


## Key Hardware Specifications

<table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; margin-bottom: 24px;">
  <tr style="background: #0f172a; color: #ffffff;">
    <th style="padding: 8px 10px; border: 1px solid #cbd5e1; text-align: left;">Category</th>
    <th style="padding: 8px 10px; border: 1px solid #cbd5e1; text-align: left;">Specification</th>
    <th style="padding: 8px 10px; border: 1px solid #cbd5e1; text-align: left;">Engineering Analysis</th>
  </tr>
  <tr>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Dimensions & Weight</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">⌀72 x 54 mm, approx 360g</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Yves Béhar cylindrical industrial styling with textured tactile perimeter ridges.</td>
  </tr>
  <tr>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Mechanical Mounting</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">ANSI Single Cylinder Deadbolt</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Replaces interior thumbturn; fastened using original through-door screws.</td>
  </tr>
  <tr>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Powertrain & Kinematics</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DC gearmotor, 90 deg stroke rotation</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Short 90-degree deadbolt stroke, primarily overcoming strike box lateral binding.</td>
  </tr>
  <tr>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Power Source & Life</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2x 3V CR123A disposable lithium cells</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Direct Wi-Fi increases standby drain; typical battery life spans 3 to 6 months.</td>
  </tr>
  <tr>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Door State Sensing</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DoorSense magnetic sensor</td>
    <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Surface mounted or flush drilled into door frame to verify physical door closure.</td>
  </tr>
</table>

## Box Contents and Included Accessories

- **August Wi-Fi Smart Lock Body**: Anodized aluminum housing with rotatable manual dial
- **Mounting Plate**: Heavy-gauge stamped steel mounting plate
- **Yellow Tailpiece Adapter**: Fits Schlage standard thick flat tailpiece
- **Blue Tailpiece Adapter**: Fits Kwikset / Weiser narrow rectangular tailpiece
- **Red Tailpiece Adapter**: Fits Baldwin / Emtek cross / half-round tailpiece
- **DoorSense Sensor**: Surface mount cover and flush mortise drill housing
- **Adhesive Masking Tape**: Holds exterior key cylinder during screw removal
