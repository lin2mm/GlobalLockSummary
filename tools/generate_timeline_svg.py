import os

svg_zh = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 480" width="100%" height="auto">
  <rect width="960" height="480" fill="#f8fafc" rx="8"/>
  <text x="480" y="32" font-size="16" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">全球主流智能锁品牌代际时间线 (自绘示意)</text>
  <text x="480" y="52" font-size="11" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">点击各代产品卡片在新标签页直达独立工程分析子页</text>
  
  <!-- Year Axis -->
  <line x1="120" y1="80" x2="900" y2="80" stroke="#cbd5e1" stroke-width="2"/>
  <text x="140" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2014-2015</text>
  <text x="320" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2017-2018</text>
  <text x="500" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2020-2021</text>
  <text x="680" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2022-2023</text>
  <text x="860" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2024-2025</text>

  <!-- Nuki -->
  <g transform="translate(40, 110)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="end">Nuki</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#94a3b8" stroke-dasharray="4 4" stroke-width="1.5"/>
    <a href="/zh/competitors" target="_blank">
      <rect x="80" y="5" width="80" height="30" rx="4" fill="#e2e8f0" stroke="#64748b"/>
      <text x="120" y="24" font-size="10" fill="#0f172a" text-anchor="middle">1.0 (2016)</text>
    </a>
    <a href="/zh/competitors-nuki-3" target="_blank">
      <rect x="420" y="5" width="90" height="30" rx="4" fill="#e0f2fe" stroke="#0284c7"/>
      <text x="465" y="24" font-size="10" fill="#0369a1" font-weight="bold" text-anchor="middle">3.0 Pro ↗</text>
    </a>
    <a href="/zh/competitors-nuki-4-pro" target="_blank">
      <rect x="620" y="5" width="90" height="30" rx="4" fill="#e0f2fe" stroke="#0284c7"/>
      <text x="665" y="24" font-size="10" fill="#0369a1" font-weight="bold" text-anchor="middle">4.0 Pro ↗</text>
    </a>
    <a href="/zh/competitors-nuki-smart-lock-ultra" target="_blank">
      <rect x="780" y="5" width="85" height="30" rx="4" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
      <text x="822" y="24" font-size="10" fill="#1e40af" font-weight="bold" text-anchor="middle">Ultra (专芯) ↗</text>
    </a>
  </g>

  <!-- Tedee -->
  <g transform="translate(40, 180)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#2563eb" text-anchor="end">Tedee</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#94a3b8" stroke-dasharray="4 4" stroke-width="1.5"/>
    <a href="/zh/competitors-tedee-pro" target="_blank">
      <rect x="420" y="5" width="90" height="30" rx="4" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
      <text x="465" y="24" font-size="10" fill="#1e40af" font-weight="bold" text-anchor="middle">PRO (模组芯) ↗</text>
    </a>
    <a href="/zh/competitors-tedee-go" target="_blank">
      <rect x="620" y="5" width="85" height="30" rx="4" fill="#f0fdf4" stroke="#16a34a"/>
      <text x="662" y="24" font-size="10" fill="#166534" font-weight="bold" text-anchor="middle">GO (夹钥匙) ↗</text>
    </a>
    <a href="/zh/competitors-tedee-go2" target="_blank">
      <rect x="780" y="5" width="85" height="30" rx="4" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
      <text x="822" y="24" font-size="10" fill="#14532d" font-weight="bold" text-anchor="middle">GO2 (Matter) ↗</text>
    </a>
  </g>

  <!-- Yale Linus -->
  <g transform="translate(40, 250)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#d97706" text-anchor="end">Yale</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#94a3b8" stroke-dasharray="4 4" stroke-width="1.5"/>
    <a href="/zh/competitors" target="_blank">
      <rect x="420" y="5" width="85" height="30" rx="4" fill="#fef3c7" stroke="#d97706"/>
      <text x="462" y="24" font-size="10" fill="#92400e" text-anchor="middle">Linus L1</text>
    </a>
    <a href="/zh/competitors-yale-linus-l2" target="_blank">
      <rect x="780" y="5" width="85" height="30" rx="4" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
      <text x="822" y="24" font-size="10" fill="#78350f" font-weight="bold" text-anchor="middle">Linus L2 ↗</text>
    </a>
  </g>

  <!-- Danalock -->
  <g transform="translate(40, 320)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0284c7" text-anchor="end">Danalock</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#94a3b8" stroke-dasharray="4 4" stroke-width="1.5"/>
    <a href="/zh/competitors" target="_blank">
      <rect x="80" y="5" width="80" height="30" rx="4" fill="#e2e8f0" stroke="#64748b"/>
      <text x="120" y="24" font-size="10" fill="#0f172a" text-anchor="middle">V2 (2015)</text>
    </a>
    <a href="/zh/competitors-danalock-v3" target="_blank">
      <rect x="250" y="5" width="90" height="30" rx="4" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
      <text x="295" y="24" font-size="10" fill="#0369a1" font-weight="bold" text-anchor="middle">V3 (多协议) ↗</text>
    </a>
  </g>

  <!-- US Section Note -->
  <g transform="translate(40, 390)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#dc2626" text-anchor="end">北美专区</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#fca5a5" stroke-dasharray="4 4" stroke-width="1.5"/>
    <rect x="80" y="5" width="110" height="30" rx="4" fill="#fee2e2" stroke="#dc2626"/>
    <text x="135" y="24" font-size="10" fill="#991b1b" text-anchor="middle">August 1st (2014)</text>
    <rect x="420" y="5" width="125" height="30" rx="4" fill="#fee2e2" stroke="#dc2626"/>
    <text x="482" y="24" font-size="10" fill="#991b1b" text-anchor="middle">August 4th / Level Bolt</text>
    <text x="820" y="24" font-size="11" fill="#7f1d1d" font-weight="bold" text-anchor="end">(注：北美呆锁标准不同，不可与欧标直接对比)</text>
  </g>
</svg>"""

svg_en = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 480" width="100%" height="auto">
  <rect width="960" height="480" fill="#f8fafc" rx="8"/>
  <text x="480" y="32" font-size="16" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">Global Premier Smart Lock Brand Iteration Timeline (Self-Drawn)</text>
  <text x="480" y="52" font-size="11" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">Click any product badge to view dedicated teardown subpage in a new tab</text>
  
  <!-- Year Axis -->
  <line x1="120" y1="80" x2="900" y2="80" stroke="#cbd5e1" stroke-width="2"/>
  <text x="140" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2014-2015</text>
  <text x="320" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2017-2018</text>
  <text x="500" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2020-2021</text>
  <text x="680" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2022-2023</text>
  <text x="860" y="74" font-size="11" font-weight="bold" fill="#64748b" text-anchor="middle">2024-2025</text>

  <!-- Nuki -->
  <g transform="translate(40, 110)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="end">Nuki</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#94a3b8" stroke-dasharray="4 4" stroke-width="1.5"/>
    <a href="/en/competitors" target="_blank">
      <rect x="80" y="5" width="80" height="30" rx="4" fill="#e2e8f0" stroke="#64748b"/>
      <text x="120" y="24" font-size="10" fill="#0f172a" text-anchor="middle">1.0 (2016)</text>
    </a>
    <a href="/en/competitors-nuki-3" target="_blank">
      <rect x="420" y="5" width="90" height="30" rx="4" fill="#e0f2fe" stroke="#0284c7"/>
      <text x="465" y="24" font-size="10" fill="#0369a1" font-weight="bold" text-anchor="middle">3.0 Pro &nearr;</text>
    </a>
    <a href="/en/competitors-nuki-4-pro" target="_blank">
      <rect x="620" y="5" width="90" height="30" rx="4" fill="#e0f2fe" stroke="#0284c7"/>
      <text x="665" y="24" font-size="10" fill="#0369a1" font-weight="bold" text-anchor="middle">4.0 Pro &nearr;</text>
    </a>
    <a href="/en/competitors-nuki-smart-lock-ultra" target="_blank">
      <rect x="780" y="5" width="85" height="30" rx="4" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>
      <text x="822" y="24" font-size="10" fill="#1e40af" font-weight="bold" text-anchor="middle">Ultra &nearr;</text>
    </a>
  </g>

  <!-- Tedee -->
  <g transform="translate(40, 180)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#2563eb" text-anchor="end">Tedee</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#94a3b8" stroke-dasharray="4 4" stroke-width="1.5"/>
    <a href="/en/competitors-tedee-pro" target="_blank">
      <rect x="420" y="5" width="90" height="30" rx="4" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
      <text x="465" y="24" font-size="10" fill="#1e40af" font-weight="bold" text-anchor="middle">PRO &nearr;</text>
    </a>
    <a href="/en/competitors-tedee-go" target="_blank">
      <rect x="620" y="5" width="85" height="30" rx="4" fill="#f0fdf4" stroke="#16a34a"/>
      <text x="662" y="24" font-size="10" fill="#166534" font-weight="bold" text-anchor="middle">GO &nearr;</text>
    </a>
    <a href="/en/competitors-tedee-go2" target="_blank">
      <rect x="780" y="5" width="85" height="30" rx="4" fill="#dcfce7" stroke="#16a34a" stroke-width="2"/>
      <text x="822" y="24" font-size="10" fill="#14532d" font-weight="bold" text-anchor="middle">GO2 (Matter) &nearr;</text>
    </a>
  </g>

  <!-- Yale Linus -->
  <g transform="translate(40, 250)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#d97706" text-anchor="end">Yale</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#94a3b8" stroke-dasharray="4 4" stroke-width="1.5"/>
    <a href="/en/competitors" target="_blank">
      <rect x="420" y="5" width="85" height="30" rx="4" fill="#fef3c7" stroke="#d97706"/>
      <text x="462" y="24" font-size="10" fill="#92400e" text-anchor="middle">Linus L1</text>
    </a>
    <a href="/en/competitors-yale-linus-l2" target="_blank">
      <rect x="780" y="5" width="85" height="30" rx="4" fill="#fde68a" stroke="#b45309" stroke-width="2"/>
      <text x="822" y="24" font-size="10" fill="#78350f" font-weight="bold" text-anchor="middle">Linus L2 &nearr;</text>
    </a>
  </g>

  <!-- Danalock -->
  <g transform="translate(40, 320)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#0284c7" text-anchor="end">Danalock</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#94a3b8" stroke-dasharray="4 4" stroke-width="1.5"/>
    <a href="/en/competitors" target="_blank">
      <rect x="80" y="5" width="80" height="30" rx="4" fill="#e2e8f0" stroke="#64748b"/>
      <text x="120" y="24" font-size="10" fill="#0f172a" text-anchor="middle">V2 (2015)</text>
    </a>
    <a href="/en/competitors-danalock-v3" target="_blank">
      <rect x="250" y="5" width="90" height="30" rx="4" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>
      <text x="295" y="24" font-size="10" fill="#0369a1" font-weight="bold" text-anchor="middle">V3 &nearr;</text>
    </a>
  </g>

  <!-- US Section Note -->
  <g transform="translate(40, 390)">
    <text x="60" y="24" font-size="13" font-family="system-ui, sans-serif" font-weight="bold" fill="#dc2626" text-anchor="end">US Deadbolt</text>
    <line x1="80" y1="20" x2="860" y2="20" stroke="#fca5a5" stroke-dasharray="4 4" stroke-width="1.5"/>
    <rect x="80" y="5" width="110" height="30" rx="4" fill="#fee2e2" stroke="#dc2626"/>
    <text x="135" y="24" font-size="10" fill="#991b1b" text-anchor="middle">August 1st (2014)</text>
    <rect x="420" y="5" width="125" height="30" rx="4" fill="#fee2e2" stroke="#dc2626"/>
    <text x="482" y="24" font-size="10" fill="#991b1b" text-anchor="middle">August 4th / Level Bolt</text>
    <text x="820" y="24" font-size="11" fill="#7f1d1d" font-weight="bold" text-anchor="end">(Notice: US Deadbolt standards differ from Euro profile)</text>
  </g>
</svg>"""

with open('assets/img/competitors/timeline-roadmap.zh.svg', 'w', encoding='utf-8') as f:
    f.write(svg_zh)
with open('assets/img/competitors/timeline-roadmap.en.svg', 'w', encoding='utf-8') as f:
    f.write(svg_en)

print("Generated timeline roadmap SVGs!")
