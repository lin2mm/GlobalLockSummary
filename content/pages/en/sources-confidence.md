---
title: "Data Sources & Confidence Tiering System"
description: "GlobalLockSummary open knowledge base data verification standards, 5-tier confidence framework (A/B/C/D/E), and per-page verification status audit."
layout: "default"
lang: "en"
---

<div class="sources-confidence-container" style="max-width: 960px; margin: 0 auto; line-height: 1.6; color: #1e293b;">

  <div class="hero-summary" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
    <h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">Data Sources &amp; Confidence Tiering Framework</h2>
    <p style="margin: 0; font-size: 0.90rem; color: #334155;">
      All physical dimensions, torque ratings, and engineering assumptions follow a strict rule: <b>no unsubstantiated claims, no memory-based estimates</b>. To help hardware engineers differentiate production-grade specifications from preliminary approximations, we establish a 5-tier (A/B/C/D/E) confidence taxonomy.
    </p>
  </div>

  <!-- Tier Definitions -->
  <!-- Classification Table (P7 Four-Tier Design) -->
  <section id="tier-definitions" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      1. Four-Tier Engineering Confidence Framework
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 16px;">
      User-facing badges combine color, icon, and text (color + icon + text) with accessible contrast ratios (&ge; 4.5:1). Internal A&ndash;E grades are maintained for auditing and hidden from public views. Red is strictly reserved for human life-safety, fire egress, and structural compliance warnings.
    </p>

    <div style="overflow-x: auto;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
        <thead>
          <tr style="background: #0f172a; color: #ffffff;">
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 140px;">Confidence Level</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 180px;">Definition &amp; Foundation</th>
            <th style="padding: 10px 12px; border: 1px solid #334155;">How Engineers Use It</th>
            <th style="padding: 10px 12px; border: 1px solid #334155;">How Not to Use It</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 180px;">Example</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534; background: #f0fdf4;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #16a34a; margin-right: 6px;"></span>🟢 Official Source
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Published national/industry standards, OEM specifications, certified laboratory test reports</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #166534;">Direct design input; verify part number revisions and regional amendments.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Do not ignore manufacturer manufacturing tolerances.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18252 cylinder profile, EN 1303 torque limits</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #854d0e; background: #fefce8;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #ca8a04; margin-right: 6px;"></span>🟡 Secondary Ref
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Third-party teardowns, comparative benchmark tests, industry media measurements</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #854d0e;">Cross-validate against at least two independent sources for feasibility studies.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Do not use as sole justification for production tooling.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Tedee 2022 tested torque, retail gearbox parameters</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #1e40af; background: #eff6ff;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #2563eb; margin-right: 6px;"></span>🔵 Engineering Hypo
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Theoretical physics models, powertrain efficiency estimates, engineering assumptions</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #1e40af;">Serves as starting point; must be experimentally calibrated on physical test benches.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Do not treat as verified ground truth in mass-production firmware.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Powertrain efficiency &eta;=35%, 4D state truth table</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #475569; background: #f8fafc;">
              <span style="display: inline-block; width: 8px; height: 8px; border: 1.5px dashed #64748b; margin-right: 6px;"></span>⚪ Unacquired (Field Check)
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Lacks unified public standards or field variations prevent cataloging</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #475569;">Cannot be assumed; requires physical measurement with precision calipers on-site.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Never guess or estimate numbers without field measurement.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Strike pocket cavity depth, weathered door sagging torque</td>
          </tr>
          <tr style="border-top: 2px solid #ef4444;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #b91c1c; background: #fef2f2;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #dc2626; margin-right: 6px;"></span>🔴 Safety Critical
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">EN 179 / EN 1125 panic egress, EN 1634 fire/smoke integrity standards</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #b91c1c;">Requires individual audit; retrofit motors must never obstruct instant manual escape.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">Never install non-approved actuators on emergency or fire barrier doors.</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Panic exit push-bars, certified fire escape doors</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <!-- Page Status Summary -->
  <section id="pages-status-summary" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      2. Per-Page Verification Status Audit
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      The table below inventories confidence distributions across the core technical sections of the platform:
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Target Page Path</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Scope &amp; Lock Families</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Tier A/B (Authoritative)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Tier C/D (Reviews &amp; Models)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Tier E (Unacquired / Pending)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">Overall Rating</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/en/euro-locks-overview" style="color: #2563eb;">/en/euro-locks-overview</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">European 7 Core Lock Models &amp; Profiles</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">18 items</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">6 items</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">4 items (strike depth, Nordic contour)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #15803d; font-weight: 600;">High (A/B dominant)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/en/design-guide" style="color: #2563eb;">/en/design-guide</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Kinematics, Power Budgets &amp; Standards</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">12 items</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">9 items (current &amp; ratio models)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">3 items (aged door torque)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #0284c7; font-weight: 600;">Moderate (Engineering model)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/en/euro-locks-catalog" style="color: #2563eb;">/en/euro-locks-catalog</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">22 European Physical Lock Models</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">14 photos verified</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">0 items</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">8 samples pending photography</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #15803d; font-weight: 600;">High (Physical benchmark)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/en/tedee-2022-smart-locks-compared" style="color: #2563eb;">/en/tedee-2022...</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">4 Smart Lock Teardown Comparison</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">0 items</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">16 items (OEM blog review)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">1 item (pending spec)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #ca8a04; font-weight: 600;">Category C (Review)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/en/locks/nordic-oval-cylinder" style="color: #2563eb;">/en/locks/nordic...</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Scandinavian Oval Cylinder Standard</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">4 items</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2 items</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">2 items (cross-section unacquired)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #854d0e; font-weight: 600;">Needs Review</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <!-- Authoritative Citations -->
  <section id="public-sources-list" style="margin-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      3. Authoritative Standards &amp; Literature Directory
    </h2>
    <div style="font-size: 0.85rem; color: #475569; line-height: 1.8;">
      <ul>
        <li><b>DIN 18252:2018-05:</b> Profile cylinders for door locks (Profilzylinder für Türschlösser).</li>
        <li><b>DIN 18251-1 / DIN 18251-2:</b> Mortise locks for doors (Einsteckschlösser).</li>
        <li><b>EN 1303:2015:</b> Building hardware - Cylinders for locks - Requirements and test methods.</li>
        <li><b>EN 12209:2016:</b> Mechanically operated locks and latches - Requirements and test methods.</li>
        <li><b>SimonsVoss 3061 Data Sheet:</b> Digital Cylinder 3061 Scandinavian Oval technical specifications (2023).</li>
        <li><b>SALTO Systems DLok Technical Catalog:</b> Electronic cylinder dimensional guide (2022).</li>
        <li><b>Tedee Technical Teardown Review (2022-03-17):</b> Comparative benchmark of European smart locks.</li>
      </ul>
      <p style="margin-top: 10px; font-size: 0.80rem; color: #64748b;">
        * Last updated: 2026-09-18 UTC. Feedback and missing literature corrections can be submitted below.
      </p>
    </div>
  </section>

</div>

### Hardware Standards & Engineering References Index

[src-din-18252](/en/sources/src-din-18252) · [src-din-18251](/en/sources/src-din-18251) · [src-en-12209](/en/sources/src-en-12209) · [src-en-1303](/en/sources/src-en-1303) · [src-ss-312](/en/sources/src-ss-312) · [src-en-179-1125](/en/sources/src-en-179-1125) · [src-nuki-spec](/en/sources/src-nuki-spec) · [src-tedee-spec](/en/sources/src-tedee-spec) · [src-tedee-2022](/en/sources/src-tedee-2022) · [src-current-estimate-formula](/en/sources/src-current-estimate-formula) · [src-motor-blog-ref](/en/sources/src-motor-blog-ref) · [src-eu-red-cybersecurity](/en/sources/src-eu-red-cybersecurity) · [src-eu-cra-regulation](/en/sources/src-eu-cra-regulation) · [src-eu-battery-regulation](/en/sources/src-eu-battery-regulation) · [src-iec-62133-un383](/en/sources/src-iec-62133-un383) · [src-field-measurement](/en/sources/src-field-measurement) · [src-as-4145-2](/en/sources/src-as-4145-2) · [src-ti-drv8213](/en/sources/src-ti-drv8213) · [src-assa-switch-contacts](/en/sources/src-assa-switch-contacts) · [src-interlink-fsr400](/en/sources/src-interlink-fsr400) · [src-ti-ldc0851](/en/sources/src-ti-ldc0851) · [src-omron-d2hw](/en/sources/src-omron-d2hw) · [src-ttlock-api](/en/sources/src-ttlock-api) · [src-august-spec](/en/sources/src-august-spec) · [src-bs-3621](/en/sources/src-bs-3621) · [src-pas-24](/en/sources/src-pas-24) · [src-era-catalog](/en/sources/src-era-catalog) · [src-tedee-2022-comparison](/en/sources/src-tedee-2022-comparison)
