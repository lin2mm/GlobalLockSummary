import os

compat_zh = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 300" width="100%" height="auto">
  <rect width="850" height="300" fill="#f8fafc" rx="8"/>
  <text x="425" y="28" font-size="15" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">2022 锁芯类型适配矩阵 (自绘图表)</text>
  <text x="425" y="46" font-size="11" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">数据采集: 2022-03-17 来源: Tedee 博文 [二手参考·厂商自述]</text>
  
  <g transform="translate(40, 65)" font-family="system-ui, sans-serif" font-size="12">
    <!-- Header -->
    <rect x="0" y="0" width="770" height="30" fill="#0f172a" rx="4"/>
    <text x="120" y="20" fill="#ffffff" font-weight="bold">锁芯类型</text>
    <text x="270" y="20" fill="#38bdf8" font-weight="bold" text-anchor="middle">Danalock V3</text>
    <text x="410" y="20" fill="#cbd5e1" font-weight="bold" text-anchor="middle">Nuki 3.0</text>
    <text x="550" y="20" fill="#60a5fa" font-weight="bold" text-anchor="middle">Tedee PRO</text>
    <text x="690" y="20" fill="#fcd34d" font-weight="bold" text-anchor="middle">Yale Linus</text>

    <!-- Row 1: Euro -->
    <rect x="0" y="32" width="770" height="36" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="20" y="55" fill="#0f172a" font-weight="600">欧洲标准锁芯 (Euro Profile)</text>
    <text x="270" y="55" fill="#166534" text-anchor="middle">换专用芯 / 转接件</text>
    <text x="410" y="55" fill="#166534" text-anchor="middle">直接夹持钥匙</text>
    <text x="550" y="55" fill="#166534" text-anchor="middle">换专用模组芯 / 贴装</text>
    <text x="690" y="55" fill="#166534" text-anchor="middle">直接夹持钥匙</text>

    <!-- Row 2: Nordic -->
    <rect x="0" y="70" width="770" height="36" fill="#f8fafc" stroke="#e2e8f0"/>
    <text x="20" y="93" fill="#0f172a" font-weight="600">北欧椭圆锁芯 (Nordic Oval)</text>
    <text x="270" y="93" fill="#166534" text-anchor="middle">专配 Scandi 版本</text>
    <text x="410" y="93" fill="#dc2626" text-anchor="middle">不支持 (无专用件)</text>
    <text x="550" y="93" fill="#166534" text-anchor="middle">专配转接件 (Adapter)</text>
    <text x="690" y="93" fill="#166534" text-anchor="middle">专配安装背板</text>

    <!-- Row 3: Swiss Round -->
    <rect x="0" y="108" width="770" height="36" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="20" y="131" fill="#0f172a" font-weight="600">瑞士圆锁芯 (Swiss Round Ø22)</text>
    <text x="270" y="131" fill="#dc2626" text-anchor="middle">不支持</text>
    <text x="410" y="131" fill="#166534" text-anchor="middle">专配夹持适配件</text>
    <text x="550" y="131" fill="#166534" text-anchor="middle">换 GERDA 瑞士芯</text>
    <text x="690" y="131" fill="#dc2626" text-anchor="middle">不支持</text>

    <!-- Row 4: UK Oval -->
    <rect x="0" y="146" width="770" height="36" fill="#f8fafc" stroke="#e2e8f0"/>
    <text x="20" y="169" fill="#0f172a" font-weight="600">英国椭圆锁芯 (UK Oval)</text>
    <text x="270" y="169" fill="#dc2626" text-anchor="middle">不支持</text>
    <text x="410" y="169" fill="#166534" text-anchor="middle">专配夹板 (选配件)</text>
    <text x="550" y="169" fill="#dc2626" text-anchor="middle">未提供原厂件</text>
    <text x="690" y="169" fill="#dc2626" text-anchor="middle">不支持</text>

    <!-- Row 5: US Deadbolt -->
    <rect x="0" y="184" width="770" height="36" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="20" y="207" fill="#0f172a" font-weight="600">北美呆锁尾轴 (US Deadbolt)</text>
    <text x="270" y="207" fill="#166534" text-anchor="middle">专配 US 版本</text>
    <text x="410" y="207" fill="#dc2626" text-anchor="middle">不支持 (结构异形)</text>
    <text x="550" y="207" fill="#dc2626" text-anchor="middle">未进入北美</text>
    <text x="690" y="207" fill="#dc2626" text-anchor="middle">不支持 (需买美规Assure)</text>
  </g>
</svg>"""

compat_en = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 300" width="100%" height="auto">
  <rect width="850" height="300" fill="#f8fafc" rx="8"/>
  <text x="425" y="28" font-size="15" font-family="system-ui, sans-serif" font-weight="bold" fill="#0f172a" text-anchor="middle">2022 Cylinder Compatibility Matrix (Self-Drawn Schematic)</text>
  <text x="425" y="46" font-size="11" font-family="system-ui, sans-serif" fill="#64748b" text-anchor="middle">Data Snapshot: 2022-03-17 Source: Tedee Blog [Secondary Reference · Vendor Self-Reported]</text>
  
  <g transform="translate(40, 65)" font-family="system-ui, sans-serif" font-size="12">
    <!-- Header -->
    <rect x="0" y="0" width="770" height="30" fill="#0f172a" rx="4"/>
    <text x="120" y="20" fill="#ffffff" font-weight="bold">Cylinder Profile</text>
    <text x="270" y="20" fill="#38bdf8" font-weight="bold" text-anchor="middle">Danalock V3</text>
    <text x="410" y="20" fill="#cbd5e1" font-weight="bold" text-anchor="middle">Nuki 3.0</text>
    <text x="550" y="20" fill="#60a5fa" font-weight="bold" text-anchor="middle">Tedee PRO</text>
    <text x="690" y="20" fill="#fcd34d" font-weight="bold" text-anchor="middle">Yale Linus</text>

    <!-- Row 1: Euro -->
    <rect x="0" y="32" width="770" height="36" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="20" y="55" fill="#0f172a" font-weight="600">Euro Profile Cylinder</text>
    <text x="270" y="55" fill="#166534" text-anchor="middle">Replace Cylinder / Adapter</text>
    <text x="410" y="55" fill="#166534" text-anchor="middle">Key-turn Clamp Plate</text>
    <text x="550" y="55" fill="#166534" text-anchor="middle">Replace GERDA Modular</text>
    <text x="690" y="55" fill="#166534" text-anchor="middle">Key-turn Clamp Plate</text>

    <!-- Row 2: Nordic -->
    <rect x="0" y="70" width="770" height="36" fill="#f8fafc" stroke="#e2e8f0"/>
    <text x="20" y="93" fill="#0f172a" font-weight="600">Nordic Oval Cylinder</text>
    <text x="270" y="93" fill="#166534" text-anchor="middle">Dedicated Scandi SKU</text>
    <text x="410" y="93" fill="#dc2626" text-anchor="middle">Not Supported</text>
    <text x="550" y="93" fill="#166534" text-anchor="middle">Dedicated Adapter</text>
    <text x="690" y="93" fill="#166534" text-anchor="middle">Dedicated Backplate</text>

    <!-- Row 3: Swiss Round -->
    <rect x="0" y="108" width="770" height="36" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="20" y="131" fill="#0f172a" font-weight="600">Swiss Round (RZ Ø22mm)</text>
    <text x="270" y="131" fill="#dc2626" text-anchor="middle">Not Supported</text>
    <text x="410" y="131" fill="#166534" text-anchor="middle">Dedicated Adapter</text>
    <text x="550" y="131" fill="#166534" text-anchor="middle">GERDA Modular Swiss</text>
    <text x="690" y="131" fill="#dc2626" text-anchor="middle">Not Supported</text>

    <!-- Row 4: UK Oval -->
    <rect x="0" y="146" width="770" height="36" fill="#f8fafc" stroke="#e2e8f0"/>
    <text x="20" y="169" fill="#0f172a" font-weight="600">UK Oval Cylinder</text>
    <text x="270" y="169" fill="#dc2626" text-anchor="middle">Not Supported</text>
    <text x="410" y="169" fill="#166534" text-anchor="middle">Clamp Plate (Optional)</text>
    <text x="550" y="169" fill="#dc2626" text-anchor="middle">Not Available</text>
    <text x="690" y="169" fill="#dc2626" text-anchor="middle">Not Supported</text>

    <!-- Row 5: US Deadbolt -->
    <rect x="0" y="184" width="770" height="36" fill="#ffffff" stroke="#e2e8f0"/>
    <text x="20" y="207" fill="#0f172a" font-weight="600">US Deadbolt Tailpiece</text>
    <text x="270" y="207" fill="#166534" text-anchor="middle">Dedicated US SKU</text>
    <text x="410" y="207" fill="#dc2626" text-anchor="middle">Not Supported</text>
    <text x="550" y="207" fill="#dc2626" text-anchor="middle">Not Supported in US</text>
    <text x="690" y="207" fill="#dc2626" text-anchor="middle">Not Supported (Requires Assure)</text>
  </g>
</svg>"""

with open('assets/img/competitors/compatibility-matrix-2022.zh.svg', 'w', encoding='utf-8') as f:
    f.write(compat_zh)
with open('assets/img/competitors/compatibility-matrix-2022.en.svg', 'w', encoding='utf-8') as f:
    f.write(compat_en)

print("Generated 2022 compatibility matrix SVGs!")
