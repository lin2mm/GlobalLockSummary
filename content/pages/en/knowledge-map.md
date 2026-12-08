---
title: "Global Lock Engineering Knowledge Map"
description: "Dual-view interactive visual index providing Hierarchical Tree View (View A) and Relational Map View (View B)."
slug: "knowledge-map.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Design Guide
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">KNOWLEDGE-MAP &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Architecture &middot; Engineering Taxonomy &amp; Relations
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Global Lock Engineering Knowledge Map</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    Connecting lock identification, dimensional standardization, mechanical compatibility, motor design, and manufacturing with unified relational data entities.
  </p>
</div>

<div style="display: flex; gap: 12px; margin-bottom: 24px;">
  <a href="#tree-view" style="display: inline-block; padding: 8px 16px; background: #0284c7; color: #ffffff; border-radius: 6px; font-weight: 700; font-size: 0.88rem; text-decoration: none;">View A: Hierarchical Tree &darr;</a>
  <a href="#relational-view" style="display: inline-block; padding: 8px 16px; background: #0f172a; color: #ffffff; border-radius: 6px; font-weight: 700; font-size: 0.88rem; text-decoration: none;">View B: Relational Map &darr;</a>
</div>


<!-- Interactive Search & Filter Component for Engineering Knowledge Map -->
<div class="knowledge-map-filter" style="margin: 20px 0; padding: 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px;">
  <div style="font-size: 0.92rem; font-weight: 700; color: #0b1d47; margin-bottom: 8px;">🔍 Interactive Search &amp; Filter</div>
  <div style="display: flex; gap: 10px; flex-wrap: wrap;">
    <input type="text" id="kmap-search-input" placeholder="Search node keywords (e.g. Backset, Torque, Tailpiece, Nuki)..." style="flex: 1; min-width: 240px; padding: 8px 12px; border: 1.5px solid #cbd5e1; border-radius: 6px; font-size: 0.88rem;" oninput="filterKnowledgeMap(this.value)">
    <button onclick="toggleAllBranches(true)" style="padding: 8px 14px; background: #0284c7; color: white; border: none; border-radius: 6px; font-weight: 700; font-size: 0.82rem; cursor: pointer;">Expand All</button>
    <button onclick="toggleAllBranches(false)" style="padding: 8px 14px; background: #64748b; color: white; border: none; border-radius: 6px; font-weight: 700; font-size: 0.82rem; cursor: pointer;">Collapse All</button>
  </div>
  <div id="kmap-search-status" style="margin-top: 8px; font-size: 0.78rem; color: #64748b;"></div>
</div>

<script>
function filterKnowledgeMap(query) {
  const q = query.trim().toLowerCase();
  const details = document.querySelectorAll('#tree-view details, #relational-view > div > div');
  let matched = 0;
  details.forEach(el => {
    const text = el.textContent.toLowerCase();
    if (!q || text.includes(q)) {
      el.style.display = '';
      if (q && el.tagName === 'DETAILS') el.open = true;
      matched++;
    } else {
      el.style.display = 'none';
    }
  });
  const status = document.getElementById('kmap-search-status');
  if (status) {
    status.textContent = q ? `Matched ${matched} knowledge nodes` : '';
  }
}

function toggleAllBranches(open) {
  document.querySelectorAll('#tree-view details').forEach(d => {
    d.open = open;
  });
}
</script>

<h2 id="tree-view">View A: Hierarchical Tree View</h2>

<div style="background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 20px; margin-bottom: 32px;">
  <div style="font-weight: 800; font-size: 1.1rem; color: #0b1d47; margin-bottom: 16px; border-bottom: 2px solid #0284c7; padding-bottom: 8px;">
    GLOBAL LOCK KNOWLEDGE BASE
  </div>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">01</span>
      <strong>01. LOCK IDENTIFICATION</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 Active Focus]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>Region:</strong> North America, Europe 5, Southeast Asia, UK &amp; ANZ, Latin America, GCC, Japan &amp; Korea, South Africa.<br>
      &bull; <strong>Lock Family:</strong> <a href="/en/locks" style="color: #0284c7; font-weight: 600;">17 regional lock family specifications &rarr;</a><br>
      &bull; <strong>Lock Model:</strong> <a href="/en/locks" style="color: #0284c7; font-weight: 600;">75 global mechanical lock cards &rarr;</a><br>
      &bull; <strong>Identification Decision Tree:</strong> <a href="/en/identify" style="color: #0284c7; font-weight: 600;">5-step interactive questionnaire &rarr;</a>
    </div>
  </details>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">02</span>
      <strong>02. DIMENSION STANDARDIZATION</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 Active Focus]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>Backset:</strong> ANSI 60/70mm, DIN 55/65mm, MIWA 51/64mm.<br>
      &bull; <strong>PZ / Centre Distance:</strong> DIN 72/92mm, French 70mm, Italian 85mm, UK 48.5/57mm.<br>
      &bull; <strong>Cylinder A/B Length:</strong> Euro-profile 3-5mm protrusion clearance.<br>
      &bull; <strong>Measurement Guide:</strong> <a href="/en/measure" style="color: #0284c7; font-weight: 600;">Dimensional benchmarks and tolerances &rarr;</a>
    </div>
  </details>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">03</span>
      <strong>03. MECHANICAL COMPATIBILITY</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 Active Focus]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>Mechanical Interface:</strong> Tailpiece, Cam, Thumbturn.<br>
      &bull; <strong>No-drill Retrofit Feasibility:</strong> Adhesive creep thresholds, clamping bracket reaction points.<br>
      &bull; <strong>Compatibility Guide:</strong> <a href="/en/design-guide" style="color: #0284c7; font-weight: 600;">Engineering design guide &rarr;</a>
    </div>
  </details>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">04</span>
      <strong>04. COMPETITOR ENGINEERING</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 Active Focus]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>Documented Competitors:</strong> <a href="/en/competitors" style="color: #0284c7; font-weight: 600;">12 benchmark models across 8 brands &rarr;</a><br>
      &bull; <strong>Generations &amp; Architecture Trade-offs:</strong> Key turners vs modular cylinders vs concealed bolts.
    </div>
  </details>

  <details open style="margin-bottom: 12px;">
    <summary style="font-weight: 700; font-size: 0.95rem; color: #0f172a; cursor: pointer; padding: 6px 0;">
      <span style="display: inline-block; width: 22px; height: 22px; line-height: 22px; text-align: center; background: #eff6ff; color: #1d4ed8; border-radius: 4px; margin-right: 8px; font-size: 0.8rem;">05</span>
      <strong>05. MOTOR &amp; POWERTRAIN</strong> <span style="font-size: 0.72rem; color: #15803d; background: #dcfce7; padding: 2px 6px; border-radius: 4px; font-weight: 600;">[Stage 1 Active Focus]</span>
    </summary>
    <div style="padding-left: 32px; font-size: 0.88rem; color: #334155; line-height: 1.8; margin-top: 6px;">
      &bull; <strong>Torque Benchmark Tables:</strong> <a href="/en/torque-current-estimate" style="color: #0284c7; font-weight: 600;">Table A, Table B, and Margin Matrix &rarr;</a><br>
      &bull; <strong>Motor Selection:</strong> Rated torque, stall peak, reduction ratios and battery discharge current.
    </div>
  </details>

  <!-- Muted Stages 2 & 3 -->
  <div style="margin-top: 20px; border-top: 1px dashed #cbd5e1; padding-top: 16px;">
    <div style="font-size: 0.85rem; font-weight: 700; color: #64748b; margin-bottom: 10px;">
      Future Development &amp; Long-term Vision (Stage 2 &amp; Stage 3 &middot; Planned)
    </div>

    <details style="margin-bottom: 8px; opacity: 0.88;">
      <summary style="font-size: 0.88rem; color: #475569; cursor: pointer;">
        <span style="color: #94a3b8; margin-right: 6px;">06</span>
        06. STATE SENSING <span style="font-size: 0.70rem; color: #64748b; background: #f1f5f9; padding: 1px 6px; border-radius: 4px;">[Stage 2 Planned]</span>
      </summary>
      <div style="padding-left: 28px; font-size: 0.82rem; color: #64748b; margin-top: 4px;">
        TMR magnetoresistive sensors, mechanical strike box plungers, microwatt power budget.
      </div>
    </details>

    <details style="margin-bottom: 8px; opacity: 0.88;">
      <summary style="font-size: 0.88rem; color: #475569; cursor: pointer;">
        <span style="color: #94a3b8; margin-right: 6px;">07</span>
        07. SAFETY &amp; COMPLIANCE <span style="font-size: 0.70rem; color: #64748b; background: #f1f5f9; padding: 1px 6px; border-radius: 4px;">[Stage 2 Planned]</span>
      </summary>
      <div style="padding-left: 28px; font-size: 0.82rem; color: #64748b; margin-top: 4px;">
        Anti-pinch current sensing, emergency mechanical clutch, fire-rated egress compliance.
      </div>
    </details>

    <details style="margin-bottom: 8px; opacity: 0.88;">
      <summary style="font-size: 0.88rem; color: #475569; cursor: pointer;">
        <span style="color: #94a3b8; margin-right: 6px;">08</span>
        08. ADAPTER &amp; MANUFACTURING <span style="font-size: 0.70rem; color: #64748b; background: #f1f5f9; padding: 1px 6px; border-radius: 4px;">[Stage 2 Planned]</span>
      </summary>
      <div style="padding-left: 28px; font-size: 0.82rem; color: #64748b; margin-top: 4px;">
        <a href="/en/adapters" style="color: #64748b; text-decoration: underline;">12 hardware adapter BOM items</a>, injection molding, CNC turning tolerances.
      </div>
    </details>

    <details style="margin-bottom: 8px; opacity: 0.88;">
      <summary style="font-size: 0.88rem; color: #475569; cursor: pointer;">
        <span style="color: #94a3b8; margin-right: 6px;">09</span>
        09. TEST &amp; EVIDENCE <span style="font-size: 0.70rem; color: #64748b; background: #f1f5f9; padding: 1px 6px; border-radius: 4px;">[Stage 2 Planned]</span>
      </summary>
      <div style="padding-left: 28px; font-size: 0.82rem; color: #64748b; margin-top: 4px;">
        Bench dyno tests, cycle endurance test rigs, 4-tier evidence confidence verification.
      </div>
    </details>
  </div>
</div>

<h2 id="relational-view">View B: Relational Map View</h2>

<div style="background: #ffffff; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 20px; margin-bottom: 32px;">
  <p style="font-size: 0.88rem; color: #475569; margin-top: 0;">
    This relational graph illustrates core entity relationships. All active links reflect verified foreign key references.
  </p>

  <div style="display: flex; flex-direction: column; gap: 16px;">
    <!-- Pipeline 1 -->
    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0284c7; padding: 12px 16px; border-radius: 6px;">
      <div style="font-size: 0.78rem; font-weight: 700; color: #0284c7; text-transform: uppercase;">Pipeline 1 &middot; Identification &amp; Dimension Standardization</div>
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin: 4px 0;">
        REGION &rarr; LOCK FAMILY &rarr; LOCK MODEL &rarr; MEASUREMENTS &rarr; COMPATIBILITY ASSESSMENT
      </div>
      <div style="font-size: 0.82rem; color: #64748b;">
        Spans 8 divisions, 17 families, and 75 models to determine retrofit feasibility.
      </div>
    </div>

    <!-- Pipeline 2 -->
    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #10b981; padding: 12px 16px; border-radius: 6px;">
      <div style="font-size: 0.78rem; font-weight: 700; color: #059669; text-transform: uppercase;">Pipeline 2 &middot; Powertrain &amp; Motor Sizing</div>
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin: 4px 0;">
        LOCK MODEL &rarr; LOAD RESISTANCE &rarr; REQUIRED TORQUE &rarr; MOTOR SELECTION &rarr; GEARBOX RATIO
      </div>
      <div style="font-size: 0.82rem; color: #64748b;">
        Matches Table A 0.4-2.5 N&middot;m resistance to brushless/brushed geared motors.
      </div>
    </div>

    <!-- Pipeline 3 -->
    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #f59e0b; padding: 12px 16px; border-radius: 6px;">
      <div style="font-size: 0.78rem; font-weight: 700; color: #d97706; text-transform: uppercase;">Pipeline 3 &middot; Manufacturing &amp; BOM</div>
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin: 4px 0;">
        LOCK MODEL &rarr; MECHANICAL INTERFACE &rarr; ADAPTER &rarr; MATERIAL / PROCESS &rarr; BOM
      </div>
      <div style="font-size: 0.82rem; color: #64748b;">
        Covers 12 mechanical adapters with injection molding and CNC precision specs.
      </div>
    </div>

    <!-- Pipeline 4 -->
    <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #8b5cf6; padding: 12px 16px; border-radius: 6px;">
      <div style="font-size: 0.78rem; font-weight: 700; color: #7c3aed; text-transform: uppercase;">Pipeline 4 &middot; Competitor Benchmarking</div>
      <div style="font-size: 0.92rem; font-weight: 700; color: #0f172a; margin: 4px 0;">
        COMPETITOR BRAND &rarr; PRODUCT MODEL &rarr; GENERATION &rarr; ARCHITECTURE &rarr; SPECIFICATIONS
      </div>
      <div style="font-size: 0.82rem; color: #64748b;">
        Benchmarking 12 models across 8 brands covering planetary and ultra-short direct drives.
      </div>
    </div>
  </div>
</div>
