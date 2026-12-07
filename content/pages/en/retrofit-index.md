---
title: "Retrofit Master Index Tree & Engineering Roadmap"
description: "Comprehensive 9-branch engineering index for smart lock retrofitting: feasibility scope, lock taxonomy, dimensional geometry, torque dynamics, power sizing, jamb sensing, wireless protocols, and market compliance."
layout: "default"
lang: "en"
---

<div class="retrofit-tree-wrap" style="max-width: 960px; margin: 0 auto; line-height: 1.6;">
<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px 20px; margin-bottom: 24px;">
<h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">Retrofit Master Index Tree</h2>
<p style="margin: 0; font-size: 0.88rem; color: #475569;">From kinematics and geometry to power sizing and regulatory compliance: 9 core branches covering smart lock retrofit engineering. Leaf nodes carry confidence badges; unreleased nodes are tagged Pending Build.</p>
</div>
<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">0 Scope &amp; Boundaries</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">Verified (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Takeaway: </b>Defines feasible retrofit domain. No one-size-fits-all claims. Panic/fire exits unsupported.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-1" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Supported vs Unsupported Scope</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-1" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Panic &amp; Fire Doors (Unsupported, Review Needed)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/patent-avoidance" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Global Diversity &amp; Reversibility</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">1 Lock Identification</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">Verified (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Takeaway: </b>Identify cylinder profile and mortise kinematics before selecting actuators.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li style="line-height: 1.5;"><a href="/en/euro-locks-overview" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Cylinder Types (Euro, Nordic, Swiss RZ, UK Oval)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/euro-locks-overview" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Lock Case Types (Single, Multipoint, Auto, Nightlatch, 5-Lever)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/measure" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Door Leaf &amp; Stile (Wood, uPVC, Narrow Aluminum)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/adapters" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Dual-Clutch Emergency Override &amp; Adapters</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">2 Measurement &amp; Geometry</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">Verified (Tier B)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Takeaway: </b>Measure 5 core dimensions. Strike pocket depth unacquired, field check required.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Cylinder Half-Lengths (A / B)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Thumbturn Diameter &amp; Projection</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Backset &amp; Centre Distance (UK PZ Pending)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #b4530915; color: #b45309; border: 1px solid #b4530940; margin-left: 6px;">Pending</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Strike Box (Pocket Depth Unacquired, Latch Width)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #b4530915; color: #b45309; border: 1px solid #b4530940; margin-left: 6px;">Unacquired</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Door-to-Frame Clearance Gap</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/measure" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Measurement Templates &amp; Data Sheet</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">3 Torque &amp; Mechanical Power</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">Verified (Tier B)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Takeaway: </b>Standard torque 1.2-2.0 N·m. Warped door torque unacquired, use 4-step diagnostic.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-3" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Torque Benchmarks (EN 12209 / OEM Ratings)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-3" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Locksmith 4-Step Jamming Diagnostics</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #ca8a0415; color: #ca8a04; border: 1px solid #ca8a0440; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/tedee-2022-smart-locks-compared" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Stroke, Rotations &amp; Action Time (360/720 deg)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #ca8a0415; color: #ca8a04; border: 1px solid #ca8a0440; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/patent-avoidance#clutch-disconnect" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Manual Escape &amp; Physical Key Override</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-1" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Multipoint Handle-Lifting Prerequisite</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">4 Electromechanical Sizing</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #d9770615; color: #d97706; border: 1px solid #d9770640;">Engineering Hypothesis (Tier D)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Takeaway: </b>1S supply, 35% efficiency models. Kelvin shunt and output shaft magnetic encoder.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Motor Sizing &amp; Gear Reduction Ratio</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Engineering Hypothesis</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">1S Lithium / Dry Cell Discharge Limits</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Engineering Hypothesis</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">H-Bridge Driver &amp; Hardware Fault Latching</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Kelvin Shunt &amp; Loaded Voltage Sensing</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Engineering Hypothesis</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Output-Shaft Magnetic Absolute Encoder</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5; color: #94a3b8;"><span style="color: #64748b;">Power Budget &amp; Battery Life (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">5 State Sensing &amp; Strike Module</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #d9770615; color: #d97706; border: 1px solid #d9770640;">Engineering Hypothesis (Tier D)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Takeaway: </b>True state truth table: door closed vs deadbolt engaged. Report unverified when offline.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li style="line-height: 1.5; color: #94a3b8;"><span style="color: #64748b;">Truth Table: Shaft, Position, Strike, Lift (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build</span></li>
<li style="line-height: 1.5; color: #94a3b8;"><span style="color: #64748b;">Bolt Engagement Sensing Options (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build</span></li>
<li style="line-height: 1.5; color: #94a3b8;"><span style="color: #64748b;">FPC Tail &amp; Strike Pocket Durability (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build</span></li>
<li style="line-height: 1.5; color: #94a3b8;"><span style="color: #64748b;">Jamb Module Power &amp; Lifespan (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build</span></li>
<li style="line-height: 1.5;"><a href="/en/field-issues#fl-04" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Report Inferred Lock or Unverified Offline</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">6 Wireless &amp; Software Stack</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">Verified (Tier B)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Takeaway: </b>Lock-to-jamb handshake, Matter-over-Thread prerequisites, bounded calibration.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li style="line-height: 1.5; color: #94a3b8;"><span style="color: #64748b;">Lock &amp; Strike Module Handshake (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">BLE, Thread, Matter Pathway</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5; color: #94a3b8;"><span style="color: #64748b;">Commercial Ecosystems (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">OTA &amp; Bounded Auto-Calibration</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">7 Safety &amp; Market Compliance</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">Verified (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Takeaway: </b>Mandatory RED cybersecurity, CRA compliance, 2027 user-replaceable battery rule.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">RED + EN 18031 Cybersecurity</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">EU Cyber Resilience Act (CRA) Class I</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Battery Mandates (UN 38.3 / Removability)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/euro-locks-overview#safety-alert" style="color: #2563eb; text-decoration: underline; font-weight: 500;">EN 12209 / EN 16867 Fire &amp; Escape</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/sources-confidence" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Privacy &amp; Anti-Leak Safeguards</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">8 Verification &amp; Data</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">Verified (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Takeaway: </b>Test matrix, confidence tiers, unverified list, and direct feedback flow.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li style="line-height: 1.5; color: #94a3b8;"><span style="color: #64748b;">Bench &amp; Field Test Checklist (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build</span></li>
<li style="line-height: 1.5;"><a href="/en/sources-confidence" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Data Sources &amp; Confidence Tiers</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="/en/sources-confidence#pages-status-summary" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Unverified Items &amp; Field Pending List</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
<li style="line-height: 1.5;"><a href="#feedback" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Submit Specs &amp; Engineering Feedback</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified</span></li>
</ul>
</div>
</section>
<div style="margin-top: 24px; padding: 12px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.82rem; color: #475569; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<span>Machine-readable JSON mirror:  <a href="/data/retrofit-index.json" style="color: #2563eb; font-weight: 600; text-decoration: underline;">/data/retrofit-index.json</a></span>
<span>Tiering System:  <a href="/en/sources-confidence" style="color: #2563eb; font-weight: 600; text-decoration: underline;">5-Tier Framework &rarr;</a></span>
</div>
</div>
