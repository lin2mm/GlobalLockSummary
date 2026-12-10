import os

os.makedirs('assets/img/competitors', exist_ok=True)

# 1. Nuki Ultra (Ø58 x 54 mm, modular cylinder)
nuki_ultra_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="auto">
  <rect width="600" height="240" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="300" y="26" font-size="14" font-weight="bold" fill="#0f172a" text-anchor="middle">Nuki Smart Lock Ultra 外形尺寸与安装剖面透视 (自绘示意，非开模依据)</text>
  <text x="300" y="44" font-size="11" fill="#64748b" text-anchor="middle">测量口径: Ø58mm 圆柱体净尺寸, 轴向厚度 54mm (含外饰环 70mm, 需换微型专用锁芯)</text>
  
  <g transform="translate(60, 65)">
    <!-- Modular Cylinder -->
    <rect x="20" y="40" width="120" height="50" rx="4" fill="#cbd5e1" stroke="#475569" stroke-width="1.5"/>
    <text x="80" y="70" font-size="11" fill="#0f172a" text-anchor="middle">专配微型欧标锁芯</text>
    <line x1="140" y1="65" x2="200" y2="65" stroke="#2563eb" stroke-width="2" stroke-dasharray="4 4"/>
    
    <!-- Base Plate -->
    <rect x="200" y="20" width="16" height="90" rx="2" fill="#94a3b8" stroke="#334155"/>
    <text x="208" y="125" font-size="10" fill="#64748b" text-anchor="middle">固定底盘</text>
    
    <!-- Ultra Body (Ø58 x 54) -->
    <rect x="220" y="25" width="110" height="80" rx="40" fill="#eff6ff" stroke="#2563eb" stroke-width="2.5"/>
    <circle cx="275" cy="65" r="22" fill="#2563eb"/>
    <circle cx="275" cy="65" r="8" fill="#ffffff"/>
    <text x="275" y="125" font-size="11" font-weight="bold" fill="#1e40af" text-anchor="middle">Ø58 mm × 厚 54 mm</text>
    <text x="275" y="140" font-size="10" fill="#64748b" text-anchor="middle">无刷电机 + 磁吸快充</text>
    
    <!-- Dimension annotations -->
    <line x1="220" y1="15" x2="330" y2="15" stroke="#0284c7" stroke-width="1.5"/>
    <text x="275" y="10" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">厚度: 54 mm</text>
  </g>
</svg>"""

with open('assets/img/competitors/nuki-ultra-teardown.svg', 'w', encoding='utf-8') as f:
    f.write(nuki_ultra_svg)

# 2. Tedee PRO (Ø45 x 55 mm, planetary)
tedee_pro_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="auto">
  <rect width="600" height="240" fill="#f8fafc" rx="8" stroke="#cbd5e1"/>
  <text x="300" y="26" font-size="14" font-weight="bold" fill="#0f172a" text-anchor="middle">Tedee PRO 外形尺寸与同轴减速剖面透视 (自绘示意，非开模依据)</text>
  <text x="300" y="44" font-size="11" fill="#64748b" text-anchor="middle">测量口径: 外径 Ø45mm, 轴向厚度 55mm (全金属同轴行星减速总成)</text>
  
  <g transform="translate(70, 65)">
    <!-- GERDA Modular Cylinder -->
    <rect x="20" y="45" width="110" height="40" rx="4" fill="#cbd5e1" stroke="#475569" stroke-width="1.5"/>
    <text x="75" y="70" font-size="11" fill="#0f172a" text-anchor="middle">GERDA 模组锁芯</text>
    
    <!-- Shaft connection -->
    <rect x="130" y="60" width="40" height="10" fill="#64748b"/>
    <text x="150" y="85" font-size="9" fill="#64748b" text-anchor="middle">直联轴</text>
    
    <!-- Tedee PRO Body (Ø45 x 55) -->
    <rect x="175" y="30" width="95" height="70" rx="35" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>
    <circle cx="222" cy="65" r="14" fill="#0284c7"/>
    <text x="222" y="120" font-size="11" font-weight="bold" fill="#0369a1" text-anchor="middle">Ø45 mm × 深 55 mm</text>
    <text x="222" y="135" font-size="10" fill="#64748b" text-anchor="middle">全金属行星齿轮箱</text>
    
    <line x1="175" y1="18" x2="270" y2="18" stroke="#0284c7" stroke-width="1.5"/>
    <text x="222" y="12" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="middle">深度: 55 mm</text>
  </g>
</svg>"""

with open('assets/img/competitors/tedee-pro-teardown.svg', 'w', encoding='utf-8') as f:
    f.write(tedee_pro_svg)

print("Generated teardown SVGs for Nuki Ultra and Tedee PRO!")
