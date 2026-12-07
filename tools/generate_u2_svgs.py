import os

os.makedirs('assets/img/competitors', exist_ok=True)

# 1. Dimensions SVG: zh & en
dims_zh = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 320" width="100%" height="auto">
  <rect width="900" height="320" fill="#f8fafc" rx="8"/>
  <text x="450" y="32" font-size="16" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">2022 年主流后装智能锁尺寸与深度对比 (按比例自绘示意)</text>
  <text x="450" y="52" font-size="11" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">数据采集: 2022-03-17 来源: Tedee 2022 横评博文 [二手参考·厂商自述]</text>
  
  <!-- Danalock V3: 59/60 x 68 mm -->
  <g transform="translate(60, 80)">
    <rect x="25" y="40" width="70" height="80" rx="35" fill="#e2e8f0" stroke="#0284c7" stroke-width="2"/>
    <circle cx="60" cy="80" r="18" fill="#38bdf8"/>
    <text x="60" y="145" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">Danalock V3</text>
    <text x="60" y="165" font-size="11" font-family="system-ui, sans-serif" fill="#475569" text-anchor="middle">外径: Ø59/60 mm</text>
    <text x="60" y="180" font-size="11" font-family="system-ui, sans-serif" fill="#dc2626" text-anchor="middle">机身深度: 68 mm</text>
    <text x="60" y="198" font-size="9" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">(原文正文写60/表格写59)</text>
  </g>

  <!-- Nuki 3.0: 110 x 60 x 60 mm -->
  <g transform="translate(260, 80)">
    <rect x="25" y="10" width="70" height="130" rx="12" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/>
    <circle cx="60" cy="50" r="24" fill="#64748b"/>
    <text x="60" y="165" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">Nuki 3.0</text>
    <text x="60" y="185" font-size="11" font-family="system-ui, sans-serif" fill="#475569" text-anchor="middle">高 110 × 宽 60 mm</text>
    <text x="60" y="200" font-size="11" font-family="system-ui, sans-serif" fill="#dc2626" text-anchor="middle">机身深度: 60 mm</text>
  </g>

  <!-- Tedee PRO: 45 x 55 mm -->
  <g transform="translate(480, 80)">
    <rect x="32" y="55" width="56" height="68" rx="28" fill="#e0f2fe" stroke="#2563eb" stroke-width="2.5"/>
    <circle cx="60" cy="89" r="14" fill="#2563eb"/>
    <text x="60" y="145" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#1e3a8a" text-anchor="middle">Tedee PRO</text>
    <text x="60" y="165" font-size="11" font-family="system-ui, sans-serif" fill="#475569" text-anchor="middle">外径: Ø45 mm</text>
    <text x="60" y="180" font-size="11" font-family="system-ui, sans-serif" fill="#16a34a" text-anchor="middle">机身深度: 55 mm</text>
    <text x="60" y="198" font-size="9" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">(体积最紧凑，凸出最小)</text>
  </g>

  <!-- Yale Linus L1: 150 x 58 x 58 mm -->
  <g transform="translate(680, 70)">
    <rect x="25" y="0" width="70" height="155" rx="14" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
    <circle cx="60" cy="45" r="22" fill="#d97706"/>
    <text x="60" y="175" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">Yale Linus L1</text>
    <text x="60" y="195" font-size="11" font-family="system-ui, sans-serif" fill="#475569" text-anchor="middle">高 150 × 宽 58 mm</text>
    <text x="60" y="210" font-size="11" font-family="system-ui, sans-serif" fill="#dc2626" text-anchor="middle">机身深度: 58 mm</text>
  </g>
</svg>"""

dims_en = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 320" width="100%" height="auto">
  <rect width="900" height="320" fill="#f8fafc" rx="8"/>
  <text x="450" y="32" font-size="16" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">2022 Smart Lock Dimensions &amp; Depth Comparison (Proportional Schematic)</text>
  <text x="450" y="52" font-size="11" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">Data Snapshot: 2022-03-17 Source: Tedee 2022 Article [Secondary Reference · Vendor Self-Reported]</text>
  
  <!-- Danalock V3 -->
  <g transform="translate(60, 80)">
    <rect x="25" y="40" width="70" height="80" rx="35" fill="#e2e8f0" stroke="#0284c7" stroke-width="2"/>
    <circle cx="60" cy="80" r="18" fill="#38bdf8"/>
    <text x="60" y="145" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">Danalock V3</text>
    <text x="60" y="165" font-size="11" font-family="system-ui, sans-serif" fill="#475569" text-anchor="middle">Diameter: Ø59/60 mm</text>
    <text x="60" y="180" font-size="11" font-family="system-ui, sans-serif" fill="#dc2626" text-anchor="middle">Depth: 68 mm</text>
    <text x="60" y="198" font-size="9" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">(Body text 60mm vs table 59mm)</text>
  </g>

  <!-- Nuki 3.0 -->
  <g transform="translate(260, 80)">
    <rect x="25" y="10" width="70" height="130" rx="12" fill="#e2e8f0" stroke="#0f172a" stroke-width="2"/>
    <circle cx="60" cy="50" r="24" fill="#64748b"/>
    <text x="60" y="165" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">Nuki 3.0</text>
    <text x="60" y="185" font-size="11" font-family="system-ui, sans-serif" fill="#475569" text-anchor="middle">H 110 × W 60 mm</text>
    <text x="60" y="200" font-size="11" font-family="system-ui, sans-serif" fill="#dc2626" text-anchor="middle">Depth: 60 mm</text>
  </g>

  <!-- Tedee PRO -->
  <g transform="translate(480, 80)">
    <rect x="32" y="55" width="56" height="68" rx="28" fill="#e0f2fe" stroke="#2563eb" stroke-width="2.5"/>
    <circle cx="60" cy="89" r="14" fill="#2563eb"/>
    <text x="60" y="145" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#1e3a8a" text-anchor="middle">Tedee PRO</text>
    <text x="60" y="165" font-size="11" font-family="system-ui, sans-serif" fill="#475569" text-anchor="middle">Diameter: Ø45 mm</text>
    <text x="60" y="180" font-size="11" font-family="system-ui, sans-serif" fill="#16a34a" text-anchor="middle">Depth: 55 mm</text>
    <text x="60" y="198" font-size="9" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">(Most compact projection)</text>
  </g>

  <!-- Yale Linus L1 -->
  <g transform="translate(680, 70)">
    <rect x="25" y="0" width="70" height="155" rx="14" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>
    <circle cx="60" cy="45" r="22" fill="#d97706"/>
    <text x="60" y="175" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">Yale Linus L1</text>
    <text x="60" y="195" font-size="11" font-family="system-ui, sans-serif" fill="#475569" text-anchor="middle">H 150 × W 58 mm</text>
    <text x="60" y="210" font-size="11" font-family="system-ui, sans-serif" fill="#dc2626" text-anchor="middle">Depth: 58 mm</text>
  </g>
</svg>"""

with open('assets/img/competitors/dimensions-compare-2022.zh.svg', 'w', encoding='utf-8') as f:
    f.write(dims_zh)
with open('assets/img/competitors/dimensions-compare-2022.en.svg', 'w', encoding='utf-8') as f:
    f.write(dims_en)

# 2. Battery Life SVG: zh & en
bat_zh = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 260" width="100%" height="auto">
  <rect width="850" height="260" fill="#f8fafc" rx="8"/>
  <text x="425" y="30" font-size="16" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">2022 标称续航对比条形图 (厂商自述数据，非独立实测)</text>
  <text x="425" y="50" font-size="11" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">单位: 标称使用月数 (数据采集: 2022-03-17 来源: Tedee 博文)</text>
  
  <g transform="translate(60, 75)" font-family="system-ui, sans-serif" font-size="12">
    <!-- Danalock -->
    <text x="140" y="22" text-anchor="end" fill="#0f172a" font-weight="600">Danalock V3 (4×CR123A)</text>
    <rect x="150" y="8" width="480" height="20" rx="4" fill="#0284c7"/>
    <text x="640" y="23" fill="#0f172a" font-weight="bold">> 12 个月</text>

    <!-- Nuki 3.0 -->
    <text x="140" y="62" text-anchor="end" fill="#0f172a" font-weight="600">Nuki 3.0 (4×AA 干电池)</text>
    <rect x="150" y="48" width="240" height="20" rx="4" fill="#64748b"/>
    <text x="400" y="63" fill="#0f172a" font-weight="bold">约 6 个月 (选装锂电约12个月)</text>

    <!-- Tedee PRO -->
    <text x="140" y="102" text-anchor="end" fill="#1e3a8a" font-weight="600">Tedee PRO (内置 3000mAh)</text>
    <rect x="150" y="88" width="340" height="20" rx="4" fill="#2563eb"/>
    <text x="500" y="103" fill="#1e3a8a" font-weight="bold">6 - 10 个月 (正文称最长可达12个月)</text>

    <!-- Yale Linus -->
    <text x="140" y="142" text-anchor="end" fill="#0f172a" font-weight="600">Yale Linus L1 (4×AA 干电池)</text>
    <rect x="150" y="128" width="300" height="20" rx="4" fill="#d97706"/>
    <text x="460" y="143" fill="#0f172a" font-weight="bold">6 - 9 个月</text>
  </g>
</svg>"""

bat_en = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 260" width="100%" height="auto">
  <rect width="850" height="260" fill="#f8fafc" rx="8"/>
  <text x="425" y="30" font-size="16" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">2022 Nominal Battery Life Comparison (Vendor Self-Reported, Not Independent Test)</text>
  <text x="425" y="50" font-size="11" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">Unit: Nominal Operating Months (Captured: 2022-03-17 Source: Tedee Blog)</text>
  
  <g transform="translate(60, 75)" font-family="system-ui, sans-serif" font-size="12">
    <!-- Danalock -->
    <text x="160" y="22" text-anchor="end" fill="#0f172a" font-weight="600">Danalock V3 (4x CR123A)</text>
    <rect x="170" y="8" width="460" height="20" rx="4" fill="#0284c7"/>
    <text x="640" y="23" fill="#0f172a" font-weight="bold">> 12 months</text>

    <!-- Nuki 3.0 -->
    <text x="160" y="62" text-anchor="end" fill="#0f172a" font-weight="600">Nuki 3.0 (4x AA Alkaline)</text>
    <rect x="170" y="48" width="240" height="20" rx="4" fill="#64748b"/>
    <text x="420" y="63" fill="#0f172a" font-weight="bold">~6 months (Optional Li-pack ~12 mos)</text>

    <!-- Tedee PRO -->
    <text x="160" y="102" text-anchor="end" fill="#1e3a8a" font-weight="600">Tedee PRO (Built-in 3000mAh)</text>
    <rect x="170" y="88" width="340" height="20" rx="4" fill="#2563eb"/>
    <text x="520" y="103" fill="#1e3a8a" font-weight="bold">6 - 10 months (Up to 12 mos in text)</text>

    <!-- Yale Linus -->
    <text x="160" y="142" text-anchor="end" fill="#0f172a" font-weight="600">Yale Linus L1 (4x AA Alkaline)</text>
    <rect x="170" y="128" width="300" height="20" rx="4" fill="#d97706"/>
    <text x="480" y="143" fill="#0f172a" font-weight="bold">6 - 9 months</text>
  </g>
</svg>"""

with open('assets/img/competitors/battery-compare-2022.zh.svg', 'w', encoding='utf-8') as f:
    f.write(bat_zh)
with open('assets/img/competitors/battery-compare-2022.en.svg', 'w', encoding='utf-8') as f:
    f.write(bat_en)

print("Generated 2022 comparison SVGs (ZH & EN) successfully!")
