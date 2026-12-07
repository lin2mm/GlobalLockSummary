---
title: "Retrofit Master Index Tree (9 Engineering Branches)"
description: "Comprehensive 9-branch engineering taxonomy for retrofit smart locks: scope boundaries, lock identification, kinematics, torque dynamics, electrical drive, sensing, protocols, and market compliance."
layout: "default"
lang: "en"
slug: "retrofit-index.html"
---

<div class="retrofit-tree-wrap" style="max-width: 960px; margin: 0 auto; line-height: 1.6;">
<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px 20px; margin-bottom: 24px;">
<h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">🌳 Retrofit Master Index Architecture Tree</h2>
<p style="margin: 0; font-size: 0.88rem; color: #475569;">From kinematic definition, physical measurement, powertrain dynamics to EU regulatory compliance. Leaf nodes link directly to granular fact cards (fact_id) and authoritative literature source cards (source_id).</p>
<div style="margin-top: 10px; font-size: 0.80rem; color: #64748b;">
  <b>Machine-Readable JSON Mirror: </b> <a href="/data/retrofit-index.json" style="color: #2563eb; text-decoration: underline;">/data/retrofit-index.json</a> &middot; <a href="/data/facts.json" style="color: #2563eb; text-decoration: underline;">/data/facts.json</a>
</div>
</div>
<section class="retrofit-branch-card" id="node-0" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">0 Scope & Boundaries</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">Verified (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Scope: </b>Defines feasible retrofit domain. No one-size-fits-all claims. Panic/fire exits unsupported.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-0-1" style="line-height: 1.5;"><a href="/en/design-guide#branch-1" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Supported vs Unsupported Scope</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-0-2" style="line-height: 1.5;"><a href="/en/design-guide#branch-1" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Panic & Fire Doors (Unsupported, Review Needed)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-0-3" style="line-height: 1.5;"><a href="/en/patent-avoidance" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Global Diversity & Reversibility</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-1" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">1 Lock Identification</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">Verified (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Scope: </b>Identify cylinder profile and mortise kinematics before selecting actuators.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-1-1" style="line-height: 1.5;"><a href="/en/euro-locks-overview" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Cylinder Types (Euro, Nordic, Swiss RZ, UK Oval)</a><a href="/en/sources/src-din-18252" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-cylinder-euro-profile">[cylinder-euro-profile]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-1-2" style="line-height: 1.5;"><a href="/en/euro-locks-overview" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Lock Case Types (Single, Multipoint, Auto, Nightlatch, 5-Lever)</a><a href="/en/sources/src-en-12209" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-mpl-handle-lift-prerequisite">[mpl-handle-lift-prerequisite]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
<li id="node-1-3" style="line-height: 1.5;"><a href="/en/measure" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Door Leaf & Stile (Wood, uPVC, Narrow Aluminum)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
<li id="node-1-4" style="line-height: 1.5;"><a href="/en/adapters" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Dual-Clutch Emergency Override & Adapters</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-2" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">2 Measurement & Geometry</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">Verified (Tier B)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Scope: </b>Measure 5 core dimensions. Strike pocket depth unacquired, field check required.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-2-1" style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Cylinder Half-Lengths (A / B)</a><a href="/en/sources/src-nuki-spec" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-cylinder-exposure-clamp">[cylinder-exposure-clamp]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-2-2" style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Thumbturn Diameter & Projection</a><a href="/en/sources/src-tedee-2022" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-knob-outer-diameter">[knob-outer-diameter]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
<li id="node-2-3" style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Backset & Centre Distance (UK PZ Pending)</a><a href="/en/sources/src-field-measurement" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-pz-multipoint-uk-pending">[pz-multipoint-uk-pending]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #dc262615; color: #dc2626; border: 1px solid #dc262640; margin-left: 6px;">Pending (Tier E)</span></li>
<li id="node-2-4" style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Strike Box (Pocket Depth Unacquired, Latch Width)</a><a href="/en/sources/src-field-measurement" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-strike-pocket-depth-pending">[strike-pocket-depth-pending]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #dc262615; color: #dc2626; border: 1px solid #dc262640; margin-left: 6px;">Unacquired (Tier E)</span></li>
<li id="node-2-5" style="line-height: 1.5;"><a href="/en/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Door-to-Frame Clearance Gap</a><a href="/en/sources/src-din-18251" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-door-gap-clearance">[door-gap-clearance]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
<li id="node-2-6" style="line-height: 1.5;"><a href="/en/measure" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Measurement Templates & Data Sheet</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-3" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">3 Torque & Mechanical Power</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">Verified (Tier B)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Scope: </b>Standard torque 1.2-2.0 N·m. Warped door torque unacquired, use 4-step diagnostic.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-3-1" style="line-height: 1.5;"><a href="/en/design-guide#branch-3" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Torque Benchmarks (EN 12209 / OEM Ratings)</a><a href="/en/sources/src-en-12209" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-torque-en12209-key-max">[torque-en12209-key-max]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-3-2" style="line-height: 1.5;"><a href="/en/design-guide#branch-3" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Locksmith 4-Step Jamming Diagnostics</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #47556915; color: #475569; border: 1px solid #47556940; margin-left: 6px;">Verified (Tier C)</span></li>
<li id="node-3-3" style="line-height: 1.5;"><a href="/en/tedee-2022-smart-locks-compared" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Stroke, Rotations & Action Time (360/720 deg)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #47556915; color: #475569; border: 1px solid #47556940; margin-left: 6px;">Verified (Tier C)</span></li>
<li id="node-3-4" style="line-height: 1.5;"><a href="/en/patent-avoidance#clutch-disconnect" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Manual Escape & Physical Key Override</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-3-5" style="line-height: 1.5;"><a href="/en/design-guide#branch-1" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Multipoint Handle-Lifting Prerequisite</a><a href="/en/sources/src-en-12209" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-mpl-handle-lift-prerequisite">[mpl-handle-lift-prerequisite]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-4" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">4 Electromechanical Sizing</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #d9770615; color: #d97706; border: 1px solid #d9770640;">Engineering Hypothesis (Tier D)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Scope: </b>1S supply, 35% efficiency models. Kelvin shunt and output shaft magnetic encoder.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-4-1" style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Motor Sizing & Gear Reduction Ratio</a><a href="/en/sources/src-current-estimate-formula" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-current-calc-single-point-basic">[current-calc-single-point-basic]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Engineering Hypothesis (Tier D)</span></li>
<li id="node-4-2" style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">1S Lithium / Dry Cell Discharge Limits</a><a href="/en/sources/src-current-estimate-formula" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-current-calc-high-torque-resistant">[current-calc-high-torque-resistant]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Engineering Hypothesis (Tier D)</span></li>
<li id="node-4-3" style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">H-Bridge Driver & Hardware Fault Latching</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
<li id="node-4-4" style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Kelvin Shunt & Loaded Voltage Sensing</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Engineering Hypothesis (Tier D)</span></li>
<li id="node-4-5" style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Output-Shaft Magnetic Absolute Encoder</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
<li id="node-4-6" style="line-height: 1.5;"><span style="color: #64748b;">Power Budget & Battery Life (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build (Tier D)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-5" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">5 State Sensing & Strike Module</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #d9770615; color: #d97706; border: 1px solid #d9770640;">Engineering Hypothesis (Tier D)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Scope: </b>True state truth table: door closed vs deadbolt engaged. Report unverified when offline.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-5-1" style="line-height: 1.5;"><span style="color: #64748b;">Truth Table: Shaft, Position, Strike, Lift (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build (Tier D)</span></li>
<li id="node-5-2" style="line-height: 1.5;"><span style="color: #64748b;">Bolt Engagement Sensing Options (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build (Tier D)</span></li>
<li id="node-5-3" style="line-height: 1.5;"><span style="color: #64748b;">FPC Tail & Strike Pocket Durability (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build (Tier D)</span></li>
<li id="node-5-4" style="line-height: 1.5;"><span style="color: #64748b;">Jamb Module Power & Lifespan (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build (Tier D)</span></li>
<li id="node-5-5" style="line-height: 1.5;"><a href="/en/field-issues#fl-04" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Report Inferred Lock or Unverified Offline</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-6" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">6 Wireless & Software Stack</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">Verified (Tier B)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Scope: </b>Lock-to-jamb handshake, Matter-over-Thread prerequisites, bounded calibration.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-6-1" style="line-height: 1.5;"><span style="color: #64748b;">Lock & Strike Module Handshake (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build (Tier D)</span></li>
<li id="node-6-2" style="line-height: 1.5;"><a href="/en/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">BLE, Thread, Matter Pathway</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
<li id="node-6-3" style="line-height: 1.5;"><span style="color: #64748b;">Commercial Ecosystems (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build (Tier D)</span></li>
<li id="node-6-4" style="line-height: 1.5;"><a href="/en/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">OTA & Bounded Auto-Calibration</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">Verified (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-7" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">7 Safety & Market Compliance</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">Verified (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Scope: </b>Mandatory RED cybersecurity, CRA compliance, 2027 user-replaceable battery rule.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-7-1" style="line-height: 1.5;"><a href="/en/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">RED + EN 18031 Cybersecurity</a><a href="/en/sources/src-eu-red-cybersecurity" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-compliance-red-cybersecurity">[compliance-red-cybersecurity]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-7-2" style="line-height: 1.5;"><a href="/en/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">EU Cyber Resilience Act (CRA) Class I</a><a href="/en/sources/src-eu-cra-regulation" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-compliance-eu-cra-class1">[compliance-eu-cra-class1]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-7-3" style="line-height: 1.5;"><a href="/en/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Battery Mandates (UN 38.3 / Removability)</a><a href="/en/sources/src-eu-battery-regulation" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-compliance-battery-removability">[compliance-battery-removability]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-7-4" style="line-height: 1.5;"><a href="/en/euro-locks-overview#safety-alert" style="color: #2563eb; text-decoration: underline; font-weight: 500;">EN 12209 / EN 16867 Fire & Escape</a><a href="/en/sources/src-en-179-1125" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-compliance-panic-egress-en179">[compliance-panic-egress-en179]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-7-5" style="line-height: 1.5;"><a href="/en/sources-confidence" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Privacy & Anti-Leak Safeguards</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-8" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">8 Verification & Data</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">Verified (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>Key Scope: </b>Test matrix, confidence tiers, unverified list, and direct feedback flow.</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-8-1" style="line-height: 1.5;"><span style="color: #64748b;">Bench & Field Test Checklist (Pending Build)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">Pending Build (Tier D)</span></li>
<li id="node-8-2" style="line-height: 1.5;"><a href="/en/sources-confidence" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Data Sources & Confidence Tiers</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-8-3" style="line-height: 1.5;"><a href="/en/sources-confidence#pages-status-summary" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Unverified Items & Field Pending List</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
<li id="node-8-4" style="line-height: 1.5;"><a href="#feedback" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Submit Specs & Engineering Feedback</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">Verified (Tier A)</span></li>
</ul>
</div>
</section>
</div>
