import os

subpages = [
    {
        "id": "tedee-go",
        "brand": "Tedee",
        "brand_icon": "/assets/img/brands/tedee.svg",
        "name_zh": "Tedee GO",
        "name_en": "Tedee GO",
        "category_zh": "Tedee · 普及型干电池外挂款 (Cost-Effective Retrofit)",
        "category_en": "Tedee · Cost-Effective Key-Turn Retrofit",
        "philosophy_zh": "告别换锁芯门槛，转向 3 节 CR123A 干电池外装夹钥匙方案，改用工程塑料外壳降低普及门槛",
        "philosophy_en": "Eliminates cylinder replacement barrier by adopting 3x CR123A key-turn retrofit in high-grade polymer chassis",
        "dims": "57 × 63 × 67 mm",
        "mounting_zh": "保留原欧标锁芯，夹持/贴装原有钥匙 (Key-turn retrofit)",
        "mounting_en": "Key-turn retrofit over existing Euro cylinder and key (clamp/adhesive)",
        "compat_zh": "欧标双向离合锁芯 (钥匙柄厚度 ≤ 4mm)",
        "compat_en": "Euro profile cylinders with emergency function (key bow thickness ≤ 4mm)",
        "torque_zh": "≥ 1.6 N·m (同 PRO 电机总成，优化减速比)",
        "torque_en": "≥ 1.6 N·m (same motor powertrain, optimized gear ratio)",
        "power_zh": "3 节 CR123A 3V 锂原电池 (续航约 6-8 个月)",
        "power_en": "3x CR123A 3V primary lithium batteries (~6-8 months battery life)",
        "radio": "BLE 5.0 (支持桥接 Tedee Bridge)",
        "history_zh": [
            "<b>2023-06 (Tedee GO 发布):</b> 专为免换芯租房用户打造，保留 Tedee 流畅电机控制算法与极小转动惯量",
            "<b>2024-03 (Tedee GO2 迭代):</b> 原生升级 Matter over Thread 硬件芯片组，增强跨生态直连体验"
        ],
        "history_en": [
            "<b>2023-06 (Tedee GO Launch):</b> Engineered for renters with no-tool installation while preserving Tedee motor algorithms",
            "<b>2024-03 (Tedee GO2 Iteration):</b> Native Matter over Thread silicon upgrade for cross-ecosystem direct connectivity"
        ],
        "source_url": "https://tedee.com/product-info/tedee-go/",
        "source_name": "Tedee GO Official Datasheet & Hardware Specifications"
    },
    {
        "id": "tedee-go2",
        "brand": "Tedee",
        "brand_icon": "/assets/img/brands/tedee.svg",
        "name_zh": "Tedee GO2",
        "name_en": "Tedee GO2",
        "category_zh": "Tedee · Matter-over-Thread 原生外挂款",
        "category_en": "Tedee · Native Matter-over-Thread Key-Turn Retrofit",
        "philosophy_zh": "沿用 GO 紧凑型干电池外壳架构，升级原生 Matter over Thread 协处理器，告别专有无线网桥",
        "philosophy_en": "Preserves GO compact polymer architecture while integrating native Matter over Thread without proprietary bridge",
        "dims": "57 × 63 × 67 mm",
        "mounting_zh": "保留原欧标锁芯，夹持原有物理钥匙 (Key-turn retrofit)",
        "mounting_en": "Key-turn retrofit over existing Euro profile cylinder and key",
        "compat_zh": "欧标双向离合锁芯 (钥匙柄厚度 ≤ 4mm)",
        "compat_en": "Euro profile cylinders with emergency clutch (key bow thickness ≤ 4mm)",
        "torque_zh": "≥ 1.6 N·m (优化静音行星齿轮系与电流检测)",
        "torque_en": "≥ 1.6 N·m (optimized low-noise planetary gear train & current sensing)",
        "power_zh": "3 节 CR123A 3V 锂原电池",
        "power_en": "3x CR123A 3V primary lithium batteries",
        "radio": "Matter over Thread (原生), BLE 5.3",
        "history_zh": [
            "<b>2024-03 (Tedee GO2 首发):</b> 欧洲首批原生集成 Matter 1.2 标准的干电池欧标外挂锁"
        ],
        "history_en": [
            "<b>2024-03 (Tedee GO2 Premiere):</b> First European native Matter 1.2 battery-operated key-turn smart lock"
        ],
        "source_url": "https://tedee.com/product-info/tedee-go2/",
        "source_name": "Tedee GO2 Official Announcement & Technical Specifications"
    },
    {
        "id": "nuki-3",
        "brand": "Nuki",
        "brand_icon": "/assets/img/brands/nuki.svg",
        "name_zh": "Nuki Smart Lock 3.0 / 3.0 Pro",
        "name_en": "Nuki Smart Lock 3.0 / 3.0 Pro",
        "category_zh": "Nuki · 内置 Wi-Fi 与标配锂电模组代",
        "category_en": "Nuki · Built-in Wi-Fi & Integrated Li-ion Generation",
        "philosophy_zh": "将 Wi-Fi 芯片集成进机身并标配 Power Pack 充电电池，彻底摆脱外置插座桥接器",
        "philosophy_en": "Integrated Wi-Fi module and bundled Power Pack rechargeable battery, eliminating wall socket bridges",
        "dims": "110 × 60 × 49 mm",
        "mounting_zh": "保留原锁芯，底板螺钉紧固或背胶固定，旋钮直接夹持钥匙柄",
        "mounting_en": "Clamps directly onto existing key with screw-fastened or adhesive mounting plate",
        "compat_zh": "欧标锁芯 (伸出量 ≥ 3mm 时螺栓固定，< 3mm 时贴装)",
        "compat_en": "Euro profile cylinders (screw clamping for ≥3mm projection, adhesive for <3mm)",
        "torque_zh": "≥ 1.2 N·m (专有 Power Pack 锂电池包额定工况)",
        "torque_en": "≥ 1.2 N·m (rated under proprietary Power Pack battery conditions)",
        "power_zh": "内置 Power Pack 可充电锂电池包 (USB-C) 或 4x AA 电池 (基础版)",
        "power_en": "Built-in rechargeable Li-ion Power Pack (USB-C) or 4x AA batteries (Base)",
        "radio": "内置直连 Wi-Fi (Pro 版无需网桥), BLE 5.0",
        "history_zh": [
            "<b>2021-11 (Nuki 3.0 / 3.0 Pro 发布):</b> 首次划分基础版与 Pro 版，Pro 版加入拉丝不锈钢旋钮与内置 Wi-Fi",
            "<b>2022-09 (白色限量版与生态升级):</b> 完善静音电机转速控制固件"
        ],
        "history_en": [
            "<b>2021-11 (Nuki 3.0 / 3.0 Pro Launch):</b> Introduced dual-tier strategy with stainless steel knob ring and built-in Wi-Fi on Pro",
            "<b>2022-09 (Firmware Evolution):</b> Optimized motor speed ramping curve to reduce audible noise"
        ],
        "source_url": "https://nuki.io/en/smart-lock-3-pro/",
        "source_name": "Nuki Smart Lock 3.0 Pro Technical Datasheet"
    },
    {
        "id": "nuki-4-pro",
        "brand": "Nuki",
        "brand_icon": "/assets/img/brands/nuki.svg",
        "name_zh": "Nuki Smart Lock 4.0 Pro",
        "name_en": "Nuki Smart Lock 4.0 Pro",
        "category_zh": "Nuki · Matter-over-Thread 生态互联标杆",
        "category_en": "Nuki · Matter-over-Thread Ecosystem Benchmark",
        "philosophy_zh": "全面拥抱 Thread 网状网络协议，在保留经典插钥匙免拆锁外观的同时将待机功耗降低 30% 以上",
        "philosophy_en": "Full adoption of Thread mesh networking, reducing idle standby power draw by over 30% while retaining classic key-turn chassis",
        "dims": "110 × 60 × 49 mm",
        "mounting_zh": "保留原锁芯，底板紧固夹持钥匙柄",
        "mounting_en": "Clamps directly onto existing key with screw/adhesive mounting backplate",
        "compat_zh": "欧标双向离合锁芯、瑞士圆锁芯、英国椭圆锁芯 (需选配适配片)",
        "compat_en": "Euro profile cylinders with double clutch, Swiss round, UK oval (with adapters)",
        "torque_zh": "≥ 1.2 N·m (额定电压下实测堵转扭矩可达 1.5 N·m)",
        "torque_en": "≥ 1.2 N·m (measured stall torque up to 1.5 N·m under rated voltage)",
        "power_zh": "标配 Nuki Power Pack 可充电锂电池包 (USB-C)",
        "power_en": "Standard Nuki Power Pack rechargeable Li-ion battery pack (USB-C)",
        "radio": "Matter over Thread, 内置 Wi-Fi, BLE 5.0",
        "history_zh": [
            "<b>2023-11 (Nuki 4.0 Pro 发布):</b> 全球首款原生支持 Matter over Thread 的后装欧标智能锁",
            "<b>2024-02 (Matter 1.2 固件更新):</b> 正式推送支持门锁把手状态上报与电池精细电量监测"
        ],
        "history_en": [
            "<b>2023-11 (Nuki 4.0 Pro Launch):</b> World's first retrofit Euro cylinder smart lock with native Matter over Thread support",
            "<b>2024-02 (Matter 1.2 Firmware):</b> Rolled out lock latch/handle state reporting and detailed battery percentage telemetry"
        ],
        "source_url": "https://nuki.io/en/smart-lock-4-pro/",
        "source_name": "Nuki Smart Lock 4.0 Pro Whitepaper & Official Press Release"
    }
]

for p in subpages:
    pid = p['id']
    
    # Generate ZH page
    zh_content = f"""---
title: "{p['brand']} {p['name_zh']} 架构拆解与后装工程分析"
description: "深度拆解 {p['brand']} {p['name_zh']} 的物理外形尺寸、安装方式透视、动力总成扭矩测试条件与版本迭代历史。"
slug: "competitors-{pid}.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/competitors" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回竞品对比总览
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">TEARDOWN &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 12px;">
    <img src="{p['brand_icon']}" alt="{p['brand']} icon" width="36" height="36"/>
    <span style="font-size: 0.82rem; font-weight: 700; color: #38bdf8; text-transform: uppercase;">
      {p['category_zh']}
    </span>
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">{p['brand']} {p['name_zh']}</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    设计思路：<b>{p['philosophy_zh']}</b>
  </p>
</div>

<h2 id="key-specs">1. 关键工程指标</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <ul style="font-size: 0.88rem; color: #334155; line-height: 1.8; margin: 0; padding-left: 20px;">
    <li><b>物理外形尺寸：</b>{p['dims']}</li>
    <li><b>安装接口方式：</b>{p['mounting_zh']}</li>
    <li><b>适配锁具范围：</b>{p['compat_zh']}</li>
    <li><b>标称输出扭矩：</b>{p['torque_zh']}</li>
    <li><b>电源与续航：</b>{p['power_zh']}</li>
    <li><b>通信总线协议：</b>{p['radio']}</li>
  </ul>
</div>

<h2 id="version-iterations">2. 版本迭代历史</h2>

<div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <ol style="font-size: 0.88rem; color: #334155; line-height: 1.8; margin: 0; padding-left: 20px;">
    {''.join(f'<li>{h}</li>' for h in p['history_zh'])}
  </ol>
</div>

<h2 id="engineering-takeaways">3. 对后装智能锁研发的启示 (工程倾向)</h2>

<div style="background: #f1f5f9; border-left: 4px solid #2563eb; border-radius: 0 8px 8px 0; padding: 16px 20px; margin-bottom: 24px;">
  <ul style="font-size: 0.88rem; color: #1e293b; line-height: 1.7; margin: 0; padding-left: 20px;">
    <li><b>传动轴向深度的权衡：</b>机身凸出若大于 60mm，极易在推拉门或反向平开门打到门框，必须优先控制厚度。</li>
    <li><b>防脱落与扭矩反作用力支点：</b>输出扭矩达 1.5 N·m 以上时，单纯依靠双面背胶极易撕裂，必须具备金属底板或螺栓机械卡位。</li>
    <li><b>机械应急钥匙通路保留：</b>设计倾向于优先兼容带有双向应急离合器 (Danger Function) 的欧标锁芯，防止电机卡滞导致锁死室外。</li>
  </ul>
</div>

<div style="padding: 12px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  官方技术出处： <a href="{p['source_url']}" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">{p['source_name']} ↗</a>
</div>
"""
    with open(f"content/pages/zh/competitors-{pid}.md", "w", encoding="utf-8") as f:
        f.write(zh_content)

    # Generate EN page
    en_content = f"""---
title: "{p['brand']} {p['name_en']} Architecture Teardown & Retrofit Analysis"
description: "In-depth engineering teardown of {p['brand']} {p['name_en']}, covering physical dimensions, mounting mechanics, torque benchmark conditions, and generational evolution."
slug: "competitors-{pid}.html"
lang: "en"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/en/competitors" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; Back to Competitor Overview
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">TEARDOWN &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 12px;">
    <img src="{p['brand_icon']}" alt="{p['brand']} icon" width="36" height="36"/>
    <span style="font-size: 0.82rem; font-weight: 700; color: #38bdf8; text-transform: uppercase;">
      {p['category_en']}
    </span>
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">{p['brand']} {p['name_en']}</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    Design Philosophy: <b>{p['philosophy_en']}</b>
  </p>
</div>

<h2 id="key-specs">1. Key Engineering Specifications</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <ul style="font-size: 0.88rem; color: #334155; line-height: 1.8; margin: 0; padding-left: 20px;">
    <li><b>Physical Dimensions:</b> {p['dims']}</li>
    <li><b>Mounting Interface:</b> {p['mounting_en']}</li>
    <li><b>Lock Compatibility:</b> {p['compat_en']}</li>
    <li><b>Nominal Torque:</b> {p['torque_en']}</li>
    <li><b>Power & Battery Life:</b> {p['power_en']}</li>
    <li><b>Radio Protocols:</b> {p['radio']}</li>
  </ul>
</div>

<h2 id="version-iterations">2. Generational Evolution History</h2>

<div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <ol style="font-size: 0.88rem; color: #334155; line-height: 1.8; margin: 0; padding-left: 20px;">
    {''.join(f'<li>{h}</li>' for h in p['history_en'])}
  </ol>
</div>

<h2 id="engineering-takeaways">3. Retrofit Engineering Implications</h2>

<div style="background: #f1f5f9; border-left: 4px solid #2563eb; border-radius: 0 8px 8px 0; padding: 16px 20px; margin-bottom: 24px;">
  <ul style="font-size: 0.88rem; color: #1e293b; line-height: 1.7; margin: 0; padding-left: 20px;">
    <li><b>Axial Depth vs Clearance:</b> Body projection exceeding 60mm risks striking narrow frame rebates on inward swinging doors.</li>
    <li><b>Torque Reaction Anchorage:</b> At torques above 1.5 N·m, adhesive tape alone degrades under thermal/shear cycles; metal base clamping is required.</li>
    <li><b>Emergency Key Bypass:</b> System architecture favors cylinders with dual-clutch emergency function (Danger Function) to prevent lockouts during motor stall.</li>
  </ul>
</div>

<div style="padding: 12px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  Official Source: <a href="{p['source_url']}" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">{p['source_name']} &nearr;</a>
</div>
"""
    with open(f"content/pages/en/competitors-{pid}.md", "w", encoding="utf-8") as f:
        f.write(en_content)

print("Generated all 4 competitor subpages (ZH & EN)!")
