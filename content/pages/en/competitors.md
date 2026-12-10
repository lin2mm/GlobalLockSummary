---
title: "Retrofit Smart Lock Competitors Engineering Benchmark"
description: "In-depth engineering comparison of leading retrofit smart locks: Nuki, Tedee, Danalock, Yale Linus across dimensions, torque, mounting, and powertrain trade-offs."
slug: "competitors.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Design Guide
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">COMPETITORS-BENCHMARK &middot; CC BY 4.0</span>
</div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">Step 0 of 7 (R&D Pipeline)</span>
  <a href="/en/site-map" style="color: #cbd5e1; text-decoration: underline;">View Full Pipeline &rarr;</a>
</div>

<div class="competitor-summary-count" style="margin-bottom: 16px; padding: 8px 14px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.85rem; font-weight: 600; color: #0b1d47;">
  📊 <strong>Catalog Summary:</strong> 8 brands, 12 models documented
</div>
<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Hardware Teardown &middot; Competitors Benchmark
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Retrofit Smart Lock Competitors Engineering Benchmark</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    Before architecting a new retrofit lock, examine how pioneer brands resolved spatial constraints, powertrain torque, and cylinder compatibility. Here are the core trade-offs.
  </p>
</div>

<div style="background: #f8fafc; border: 1.5px solid #64748b; border-radius: 8px; padding: 14px 18px; margin-bottom: 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
  <div>
    <span style="font-weight: 700; color: #0f172a; font-size: 0.92rem;">📈 View Enterprise Scale & Public Market Signals:</span>
    <span style="font-size: 0.82rem; color: #475569;">Verified corporate revenue growth, deployments, and European macro estimates</span>
  </div>
  <a href="/en/market-signals" style="padding: 6px 14px; background: #0f172a; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.82rem; font-weight: 700;">
    View Public Signals &rarr;
  </a>
</div>

<div style="background: #f0fdf4; border: 1.5px solid #22c55e; border-radius: 8px; padding: 14px 18px; margin-bottom: 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
  <div>
    <span style="font-weight: 700; color: #166534; font-size: 0.92rem;">📚 Explore Curated Global Smart Lock External Reviews & Benchmark Index:</span>
    <span style="font-size: 0.82rem; color: #475569;">15 verified independent teardowns, lab audits, and vendor technical posts</span>
  </div>
  <a href="/en/competitor-reviews" style="padding: 6px 14px; background: #16a34a; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.82rem; font-weight: 700;">
    View Reviews Index &rarr;
  </a>
</div>

<div style="background: #eff6ff; border: 1.5px solid #3b82f6; border-radius: 8px; padding: 14px 18px; margin-bottom: 20px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px;">
  <div>
    <span style="font-weight: 700; color: #1e40af; font-size: 0.92rem;">📅 Explore Product Evolution Timeline & Launch Dates:</span>
    <span style="font-size: 0.82rem; color: #475569;">Tracing retrofit mounting types and key iterations from Gen 1 to present</span>
  </div>
  <a href="/en/competitors-timeline" style="padding: 6px 14px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 4px; font-size: 0.82rem; font-weight: 700;">
    View Iteration Timeline &rarr;
  </a>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  [Key Takeaway]: Evaluate generational evolution across 8 premier brands, focusing on key-turn vs dedicated cylinder retrofit trade-offs.
</div>

<h2 id="comparison-table">1. Flagship Models Engineering Specification Matrix</h2>

<div style="overflow-x: auto; margin-bottom: 32px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #0f172a; color: #ffffff;">
        <th style="padding: 10px 12px; border: 1px solid #334155;">Brand &amp; Model</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">Dimensions (H×W×D)</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">Mounting Interface</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">Target Systems</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">Rated Torque</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">Power Supply</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">Connectivity</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">Design Trade-offs</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">Source Reference</th>
      </tr>
    </thead>
    <tbody>
      
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700;">
          <div style="display: flex; align-items: center; gap: 8px;">
            <img src="/assets/img/brands/nuki.svg" alt="Nuki icon" width="28" height="28" style="vertical-align: middle;"/>
            <div>
              <a href="/en/competitors-nuki-smart-lock-ultra.html" style="color: #2563eb; text-decoration: underline; font-weight: 700;">Nuki Smart Lock Ultra</a>
              <div style="font-size: 0.72rem; color: #64748b; font-weight: 500;">5th Gen (Brushless)</div>
            </div>
          </div>
        </td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace; font-size: 0.80rem;">⌀57 × 58 mm (weight 250 g, with Universal Cylinder)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Dedicated mini-Euro cylinder replacement</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Euro profile cylinder systems only</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem; font-weight: 600; color: #0f172a;">≥ 1.8 N·m (Nominal working torque)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Integrated Li-ion rechargeable battery (magnetic cable)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem;">Thread, Matter, BLE 5.0, Wi-Fi 2.4GHz</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem; color: #475569;">Extreme miniaturization trades off key clamping for dedicated cylinder</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.78rem;">
          <a href="https://nuki.io/en/smart-lock-ultra/" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Nuki Ultra Official Technical Specifications ↗</a>
        </td>
      </tr>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700;">
          <div style="display: flex; align-items: center; gap: 8px;">
            <img src="/assets/img/brands/tedee.svg" alt="Tedee icon" width="28" height="28" style="vertical-align: middle;"/>
            <div>
              <a href="/en/competitors-tedee-pro.html" style="color: #2563eb; text-decoration: underline; font-weight: 700;">Tedee PRO</a>
              <div style="font-size: 0.72rem; color: #64748b; font-weight: 500;">Flagship (Metal Planetary)</div>
            </div>
          </div>
        </td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace; font-size: 0.80rem;">45 × 45 × 45 mm</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Modular cylinder set-screw clamping or shaft adapter</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Euro profile (GERDA modular), Nordic oval, Swiss RZ</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem; font-weight: 600; color: #0f172a;">2.0 N·m (Official Spec)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Built-in 3000mAh LiPo rechargeable battery</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem;">BLE 5.0, Apple HomeKit, Bridge (Thread on GO2)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem; color: #475569;">Ultra-small Dia 45mm form factor prevents user-replaceable standard batteries</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.78rem;">
          <a href="https://tedee.com/product-info/tedee-pro/" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Tedee Official Hardware Specifications & Whitepaper ↗</a>
        </td>
      </tr>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700;">
          <div style="display: flex; align-items: center; gap: 8px;">
            <img src="/assets/img/brands/danalock.svg" alt="Danalock icon" width="28" height="28" style="vertical-align: middle;"/>
            <div>
              <a href="/en/competitors-danalock-v3.html" style="color: #2563eb; text-decoration: underline; font-weight: 700;">Danalock V3</a>
              <div style="font-size: 0.72rem; color: #64748b; font-weight: 500;">3rd Gen (Universal Backplate)</div>
            </div>
          </div>
        </td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace; font-size: 0.80rem;">59 × 59 × 68 mm (official specs, depth 68mm)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Stamped steel baseplate secured via cylinder through-bolts</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Euro profile, US deadbolt tailpiece, Scandinavian oval</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem; font-weight: 600; color: #0f172a;">≥ 1.5 N·m</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">4x CR123A primary lithium batteries</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem;">BLE, Z-Wave Plus, Zigbee, Apple HomeKit (SKU-specific)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem; color: #475569;">Rigid universal backplate, but 65mm axial projection increases door frame collision risk</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.78rem;">
          <a href="https://danalock.com/products/danalock-v3-smart-lock/" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Danalock V3 Technical Product Sheet ↗</a>
        </td>
      </tr>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700;">
          <div style="display: flex; align-items: center; gap: 8px;">
            <img src="/assets/img/brands/yale.svg" alt="Yale icon" width="28" height="28" style="vertical-align: middle;"/>
            <div>
              <a href="/en/competitors-yale-linus-l2.html" style="color: #2563eb; text-decoration: underline; font-weight: 700;">Yale Linus Smart Lock L2</a>
              <div style="font-size: 0.72rem; color: #64748b; font-weight: 500;">2nd Gen (Built-in Wi-Fi)</div>
            </div>
          </div>
        </td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace; font-size: 0.80rem;">51.7 × 146.2 × 45.75 mm (without thumb turn, official datasheet)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Dual-wing quick clamp or high-strength adhesive plate</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Euro profile, UK oval, Scandinavian profile</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem; font-weight: 600; color: #0f172a;">≥ 1.6 N·m</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Removable custom Li-ion battery pack with USB-C</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem;">Wi-Fi (Native), BLE 5.3, Matter over Thread</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem; color: #475569;">Slim vertical profile with native Wi-Fi, but 146mm height may interfere with door handle</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.78rem;">
          <a href="https://www.yalehome.com/uk/en/products/smart-products/smart-locks/yale-linus-smart-lock-l2" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Yale Home UK Linus L2 Official Datasheet ↗</a>
        </td>
      </tr>
    </tbody>
  </table>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  Related Navigation:  <a href="/en/design-guide" style="color: #2563eb; text-decoration: underline;">Design Guide</a> &middot; <a href="/en/dimension-reference" style="color: #2563eb; text-decoration: underline;">Dimension Benchmark</a> &middot; <a href="/en/retrofit-index" style="color: #2563eb; text-decoration: underline;">Retrofit Index</a>
</div>


<h2 id="tedee-2022-snapshot">2022 Smart Lock Benchmark Snapshot (Tedee Literature)</h2>

<div class="reliability-banner" style="background: #fffbeb; border: 1.5px solid #f59e0b; border-radius: 8px; padding: 16px; margin-bottom: 24px;">
  <div style="font-weight: 700; color: #92400e; margin-bottom: 6px;">
    ⚠️ Data Classification: [Secondary Reference &middot; Vendor Self-Reported]
  </div>
  <div style="font-size: 0.88rem; color: #78350f; line-height: 1.6;">
    Data in this section is compiled from Tedee's official blog post published on March 21, 2022: <i>"The best smart locks for 2022: tedee, Nuki, Danalock, and Linus compared"</i> (baseline survey date: March 17, 2022; <a href="https://tedee.com/the-best-smart-locks-for-2022-tedee-nuki-danalock-and-linus-compared/" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Tedee Official Blog Post ↗</a>).
    The author states at the beginning: <i>"This article is not an objective market report and reflects our own perspective."</i>
    We strictly follow engineering neutrality: <b>no third-party images or paragraphs are copied; all charts are self-drawn SVGs; all specifications serve as historical literature snapshots rather than independent lab certifications</b>.
    For full analysis, see the dedicated literature page: <a href="/en/tedee-2022-smart-locks-compared" style="color: #2563eb; text-decoration: underline; font-weight: 600;">Tedee 2022 Smart Lock Literature &amp; Matrix &rarr;</a>
  </div>
</div>

<div style="margin-bottom: 24px;">
  <h3 style="font-size: 1.1rem; color: #0f172a; margin-bottom: 12px;">1. Dimensions &amp; Depth Comparison (Proportional Schematic)</h3>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center;">
    <img src="/assets/img/competitors/dimensions-compare-2022.en.svg" alt="2022 Smart Lock Dimensions Comparison" style="max-width: 100%; height: auto;"/>
    <p style="font-size: 0.82rem; color: #64748b; margin-top: 8px; margin-bottom: 0;">
      Note: Danalock V3 is stated as 60mm diameter in article text vs 59mm in comparison table. Projection depth rank: Tedee (55mm) &lt; Yale (58mm) &lt; Nuki (60mm) &lt; Danalock (68mm).
    </p>
  </div>
</div>

<div style="margin-bottom: 24px;">
  <h3 style="font-size: 1.1rem; color: #0f172a; margin-bottom: 12px;">2. Cylinder Compatibility Matrix</h3>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center;">
    <img src="/assets/img/competitors/compatibility-matrix-2022.en.svg" alt="2022 Smart Lock Cylinder Compatibility Matrix" style="max-width: 100%; height: auto;"/>
  </div>
</div>

<div style="margin-bottom: 24px;">
  <h3 style="font-size: 1.1rem; color: #0f172a; margin-bottom: 12px;">3. Nominal Battery Life Bar Chart (Vendor Self-Reported)</h3>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; text-align: center;">
    <img src="/assets/img/competitors/battery-compare-2022.en.svg" alt="2022 Battery Life Comparison" style="max-width: 100%; height: auto;"/>
    <p style="font-size: 0.82rem; color: #64748b; margin-top: 8px; margin-bottom: 0;">
      Note: Tedee states up to 12 months in body text vs 6-10 months in matrix. All values reflect vendor nominal claims, omitting cold winter degradation or high-friction multipoint locks.
    </p>
  </div>
</div>

<table class="data-table" style="width: 100%; border-collapse: collapse; margin-bottom: 30px; font-size: 0.86rem;">
  <thead>
    <tr style="background: #0f172a; color: #ffffff; text-align: left;">
      <th style="padding: 10px; border: 1px solid #334155;">Dimension</th>
      <th style="padding: 10px; border: 1px solid #334155;">Danalock V3</th>
      <th style="padding: 10px; border: 1px solid #334155;">Nuki Smart Lock 3.0</th>
      <th style="padding: 10px; border: 1px solid #334155;">Tedee PRO (2022)</th>
      <th style="padding: 10px; border: 1px solid #334155;">Yale Linus L1</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">Chassis &amp; Interaction</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Cylinder knob (with Twist Assist)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Rectangular body + ring button &amp; knob</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Compact micro cylinder + center push button</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Elongated oval aluminum chassis + knob</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">Nominal Torque (Claimed)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.5 N·m (Article claimed 1.2 N·m tested)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">≥ 1.2 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">2.0 N·m Official Spec (2022 article claimed up to 1.5 N·m)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">1.5 N·m (Article claimed 1.2 N·m tested)</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">Gearbox Lifespan Claim</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not stated</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not stated</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Over 10 years when torque &lt; 1.2 N·m</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not stated</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">Historical Price (2022-03)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">~150 EUR</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">~150 EUR (Pro ~250 EUR)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">~280 EUR (Bundle with bridge ~400 EUR)</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">~250 EUR</td>
    </tr>
    <tr>
      <td style="padding: 8px; border: 1px solid #e2e8f0; font-weight: 600;">AV-Test Security Certification</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not certified</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Certified Smart Home Product</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Certified Smart Home Product</td>
      <td style="padding: 8px; border: 1px solid #e2e8f0;">Not certified</td>
    </tr>
  </tbody>
</table>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <span></span>
  <a href="/en/design-guide" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">Next: 1. Identify Lock &rarr;</a>
</div>

  <a href="/en/competitors-august-wifi" style="padding: 16px; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; text-decoration: none; color: #0f172a; display: block; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <div style="font-size: 0.76rem; font-weight: 700; color: #0284c7; text-transform: uppercase; margin-bottom: 4px;">North America Deadbolt</div>
    <div style="font-weight: 700; font-size: 1.05rem; margin-bottom: 6px;">August Wi-Fi (4th Gen)</div>
    <div style="font-size: 0.82rem; color: #64748b;">⌀72mm compact cylinder knob, retains exterior cylinder with built-in Wi-Fi.</div>
  </a>
  <a href="/en/competitors-level-bolt" style="padding: 16px; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; text-decoration: none; color: #0f172a; display: block; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <div style="font-size: 0.76rem; font-weight: 700; color: #0284c7; text-transform: uppercase; margin-bottom: 4px;">Invisible In-Bore Architecture</div>
    <div style="font-weight: 700; font-size: 1.05rem; margin-bottom: 6px;">Level Bolt (Invisible Core)</div>
    <div style="font-size: 0.82rem; color: #64748b; margin-bottom: 6px;">Fully concealed inside ANSI 54mm (2-1/8") bore, zero exterior visual alteration.</div>
    <div style="font-size: 0.76rem; color: #2563eb; text-decoration: underline;">Official Spec Source: level.co/level-bolt ↗</div>
  </a>


## All Documented Competitors


## 12 Leading Retrofit Smart Lock Packshots Gallery

<div class="competitor-grid-cards" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(180px, 1fr)); gap: 16px; margin: 20px 0;">
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-august-wifi" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/august-wifi-front.webp" alt="August Wi-Fi" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">August Wi-Fi</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-danalock-v3" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/danalock-v3-front.jpg" alt="Danalock V3" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">Danalock V3</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-level-bolt" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/level-bolt-front.jpg" alt="Level Bolt" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">Level Bolt</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-loqed-touch" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/loqed-touch-front.jpg" alt="LOQED Touch" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">LOQED Touch</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-nuki-3" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/nuki-3-front.jpg" alt="Nuki 3.0" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">Nuki 3.0</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-nuki-4-pro" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/nuki-4-pro-front.jpg" alt="Nuki 4.0 Pro" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">Nuki 4.0 Pro</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-nuki-smart-lock-ultra" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/nuki-smart-lock-ultra-front.webp" alt="Nuki Ultra" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">Nuki Ultra</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-switchbot-lock-pro" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/switchbot-lock-pro-front.jpg" alt="SwitchBot Pro" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">SwitchBot Pro</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-tedee-go" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/tedee-go-front.jpg" alt="Tedee GO" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">Tedee GO</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-tedee-go2" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/tedee-go2-front.png" alt="Tedee GO2" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">Tedee GO2</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-tedee-pro" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/tedee-pro-front.jpg" alt="Tedee PRO" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">Tedee PRO</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
  <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 12px; text-align: center; box-shadow: 0 1px 3px rgba(0,0,0,0.05);">
    <a href="/en/competitors-yale-linus-l2" style="text-decoration: none; color: inherit; display: block;">
      <div style="width: 100%; height: 110px; background: #f8fafc; border-radius: 6px; display: flex; align-items: center; justify-content: center; margin-bottom: 8px;">
        <img src="/assets/competitors/photos/yale-linus-l2-front.jpg" alt="Yale Linus L2" style="max-height: 96px; max-width: 96px; object-fit: contain;" />
      </div>
      <div style="font-weight: 700; font-size: 0.88rem; color: #0f172a; margin-bottom: 4px;">Yale Linus L2</div>
      <div style="font-size: 0.72rem; color: #64748b;">Authentic Photo · Unverified</div>
    </a>
  </div>
</div>

<div style="overflow-x: auto; margin-bottom: 24px;">
<table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left;">
  <thead>
    <tr style="background: #0f172a; color: #ffffff;">
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Brand</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Model & Generation</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Engineering Detail</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Rated Working Torque</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Source Tier</th>
      <th style="padding: 10px; border: 1px solid #cbd5e1;">Photo Status</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">Nuki</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Smart Lock 3.0 / 3.0 Pro (Gen 3)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-nuki-3" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">≥ 1.2 N·m</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f0fdf4; color: #166534; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Official Material</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">Nuki</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Smart Lock 4.0 Pro (Gen 4)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-nuki-4-pro" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">≥ 1.2 N·m (Stall 1.5)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f0fdf4; color: #166534; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Official Material</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">Nuki</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Smart Lock Ultra (Gen 5)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-nuki-smart-lock-ultra" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">≥ 1.8 N·m</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #fefce8; color: #854d0e; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Secondary Reference</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">Tedee</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Tedee PRO (Gen 2)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-tedee-pro" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">2.0 N·m (Spec) / 1.2-1.5 N·m (Blog)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f0fdf4; color: #166534; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Official / Secondary</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">Tedee</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Tedee GO (Gen 3)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-tedee-go" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">≥ 1.6 N·m</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f0fdf4; color: #166534; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Official Material</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">Tedee</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Tedee GO2 (Gen 4)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-tedee-go2" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">≥ 1.6 N·m</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f0fdf4; color: #166534; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Official Material</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">LOQED</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Touch Smart Lock (Gen 1)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-loqed-touch" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">≥ 2.0 N·m</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f0fdf4; color: #166534; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Official Material</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">SwitchBot</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Lock Pro (Gen 2)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-switchbot-lock-pro" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">≥ 1.6 N·m</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f0fdf4; color: #166534; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Official Material</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">Danalock</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Danalock V3 (Gen 3)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-danalock-v3" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">≥ 1.5 N·m</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #fefce8; color: #854d0e; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Secondary Reference</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">Yale</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Linus L2 (Gen 2)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-yale-linus-l2" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">≥ 1.6 N·m</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f0fdf4; color: #166534; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Official Material</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">August</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Wi-Fi Smart Lock (Gen 4)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-august-wifi" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">Unacquired</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f1f5f9; color: #475569; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Unacquired</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
    <tr>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700;">Level</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Level Bolt (Gen 1)</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/en/competitors-level-bolt" style="color: #2563eb; font-weight: 600;">View Details →</a></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace;">Unacquired</td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="padding: 2px 6px; background: #f1f5f9; color: #475569; border-radius: 4px; font-weight: 600; font-size: 0.78rem;">Unacquired</span></td>
      <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size: 0.8rem; color: #64748b;">Schematic Diagram</span></td>
    </tr>
  </tbody>
</table>
</div>

## Retrofit Smart Lock Generational Evolution & Architecture (K9)

Building upon the 2022 Tedee benchmark comparison (Tedee PRO / Nuki 3.0 / Danalock V3 / Yale Linus), this repository tracks the mechanical coupling, powertrain reduction, rated torque, and sensor evolution across mainstream retrofit smart locks from 2022 to 2026.

### 1. Brand Generational Evolution & Specifications

| Brand & Model | Generation | Mechanical Coupling | Form Factor | Rated / Peak Torque | Gearbox Powertrain | Noise (1m) | Power Supply | Cylinder Compatibility | Provenance Rating |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Nuki Smart Lock 3.0** | Gen 3 | Key encapsulation adapter | 110×60×60 mm | ~1.2 N·m | Multi-stage plastic reduction | ~58 dB(A) | 4×AA / Battery Pack | Euro dual-clutch cylinder | Vendor Claim / Reviews |
| **Nuki Smart Lock 4.0 Pro** | Gen 4 | Key adapter / Matter enabled | 110×60×60 mm | ~1.2 N·m | Acoustic-optimized gearbox | ~54 dB(A) | Integrated rechargeable pack | Euro + Round cylinders | Official Spec / Reviews |
| **Nuki Smart Lock Ultra** | Gen 5 (Flagship) | **Semi-replacement** (Brushless cylinder) | 30% diameter reduction | High torque rated (Pending) | Brushless planetary gear | < 50 dB(A) | Built-in Li-ion (USB-C) | Dedicated proprietary cylinder | Vendor Announcement (Pending) |
| **Tedee PRO** | Pro Gen | CNC aluminum compact knob | 45×55 mm dia | 2.0 N·m (Claimed) / 1.2~1.5 (Blog) | All-metal planetary reducer | < 45 dB(A) | Built-in rechargeable Li-ion | Euro dedicated short cylinder | Blog Test / Vendor Claim |
| **Tedee GO / GO2** | Entry Gen | ABS quick clamp on key | 57×63×67 mm | 1.6 N·m (Claimed) | Hybrid composite gearbox | ~52 dB(A) | 3×CR122 (Replaceable) | Euro dual-clutch key | Official Spec / Pending |
| **SwitchBot Lock Pro** | Pro Gen | Universal multi-knob clamp | 120×59×84 mm | Unacquired (Retailer 20kgf·cm pending) | Dual-stage high-torque gears | ~50 dB(A) | 4×AA or Dual Pack | Tailpiece, Euro key, Round | Official Spec / Retailer Pending |
| **Yale Linus Smart Lock L2** | Gen 2 | Auto-clamping key/turn clamp | 282×52×28 mm | High torque rated (Pending) | All-metal 2-stage gearset | < 50 dB(A) | Dedicated rechargeable pack | Euro / Scandinavian profiles | Official Spec / Weight variance |
| **Level Bolt** | Bolt Gen | **Concealed In-Door** replacement | Fully hidden in bore hole | Unacquired (ANSI Deadbolt) | Micro geared motor | Near-silent | 1×CR2 in bolt core | Standard ANSI bore only | Vendor Spec / Unacquired |

---

### 2. Retrofit Architecture Classification

To prevent comparing apples to oranges, retrofit systems are classified into three distinct physical architectures:

| Architecture | Representative Models | Engineering Characteristics |
| :--- | :--- | :--- |
| **Pure Non-Invasive Retrofit** | SwitchBot Lock Pro, Tedee GO, August Wi-Fi, Yale Linus L2 | Preserves existing cylinder intact; mounts over interior key/knob, 100% rental friendly |
| **Semi-Replacement with Cylinder** | Nuki Smart Lock Ultra, Tedee PRO, Danalock V3 (modular) | Replaces interior cylinder half with proprietary precision shaft; ultra-compact (45mm dia) |
| **Concealed In-Door Deadbolt** | Level Bolt | Drive train fits entirely inside door borehole; invisible from outside, standard ANSI bore only |

---

### 3. Engineering Takeaways & Physical Limits

| Engineering Domain | Physical Boundary & Trade-offs | Design Recommendations |
| :--- | :--- | :--- |
| **Volume vs. Torque** | Key clamp requires rotation clearance (R ≥ 28mm), keeping body diameter > 55mm | Dedicated short cylinders allow reducing radius below 18mm for compact design |
| **Gear Ratio & Acoustics** | High-speed motors (>6000 RPM) with plastic gears wear and whine (>55 dB) | Precision metal planetary reducers cost 3× more but ensure longevity and quietness |
| **Door State Sensing** | Single Hall or internal gyros cannot eliminate false lockout anomalies | Rigorous solutions pair an external frame magnet with an internal angle encoder |
