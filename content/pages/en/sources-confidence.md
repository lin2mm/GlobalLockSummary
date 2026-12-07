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
  <section id="tier-definitions" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      1. Confidence Tiers &amp; Engineering Application Boundaries
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>Conclusion:</b> Tier A specifications are ready for tooling and compliance certification; Tier B fits standard brand accessories; Tiers C and D serve solely for feasibility modeling; Tier E must never be used for manufacturing without physical field measurements.
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1; width: 14%;">Tier / Badge</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1; width: 22%;">Source Type &amp; Definition</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1; width: 32%;">Allowed Engineering Uses</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1; width: 32%;">Prohibited Uses</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #15803d;">Tier A · Standards</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Official regional standards (e.g., DIN 18252, EN 1303, EN 12209)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Baseline for hardware tooling, CNC machining tolerance, and safety compliance.</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c;">Cannot represent field door sagging, thermal warpage, or faulty installations.</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #0284c7;">Tier B · OEM Manuals</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Official manufacturer engineering datasheets or CAD drawings (e.g., SimonsVoss, Tedee)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Direct mating with brand-specific adapters, tailpieces, and rated motor profiles.</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c;">Cannot be generalized to unverified third-party clones or legacy locksets.</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #ca8a04;">Tier C · Literature &amp; Reviews</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Published technical teardowns, locksmith reports, third-party evaluations</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Feasibility research, competitive benchmarking, and common failure mode tracking.</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c;">Cannot serve as precision fit benchmarks due to potential measurement errors.</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #d97706;">Tier D · Engineering Hypotheses</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Theoretical calculations (e.g., 1S supply, 35% efficiency, 10 rpm current budgets)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Guiding motor gear ratios, battery discharge limits, and preliminary PCB power routing.</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c;">Cannot substitute for environmental chamber tests, drop tests, or stall limits.</td>
          </tr>
          <tr style="background: #fffbeb;">
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #b45309;">Tier E · Unacquired / Pending</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Missing or conflicting public literature (e.g., aged door jam torque, strike box pocket depth)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Acts as an explicit reminder for engineers to collect field samples with calipers.</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c; font-weight: 600;">Strictly prohibited from production drawings and volume manufacturing.</td>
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
