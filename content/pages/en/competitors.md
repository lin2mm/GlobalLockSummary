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

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Hardware Teardown &middot; Competitors Benchmark
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Retrofit Smart Lock Competitors Engineering Benchmark</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    Before architecting a new retrofit lock, examine how pioneer brands resolved spatial constraints, powertrain torque, and cylinder compatibility. Here are the core trade-offs.
  </p>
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
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace; font-size: 0.80rem;">95 × 60 × 54 mm</td>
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
              <a href="/en/competitors-tedee-pro.html" style="color: #2563eb; text-decoration: underline; font-weight: 700;">Tedee Tedee PRO</a>
              <div style="font-size: 0.72rem; color: #64748b; font-weight: 500;">Flagship (Metal Planetary)</div>
            </div>
          </div>
        </td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace; font-size: 0.80rem;">45 × 45 × 45 mm</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Modular cylinder set-screw clamping or shaft adapter</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">Euro profile (GERDA modular), Nordic oval, Swiss RZ</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem; font-weight: 600; color: #0f172a;">≥ 1.8 N·m (Peak stall up to 2.2 N·m)</td>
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
              <a href="/en/competitors-danalock-v3.html" style="color: #2563eb; text-decoration: underline; font-weight: 700;">Danalock Danalock V3</a>
              <div style="font-size: 0.72rem; color: #64748b; font-weight: 500;">3rd Gen (Universal Backplate)</div>
            </div>
          </div>
        </td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace; font-size: 0.80rem;">59 × 59 × 65 mm</td>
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
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace; font-size: 0.80rem;">146 × 52 × 58 mm</td>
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
