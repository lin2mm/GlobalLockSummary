import os

products = [
    {
        "id": "switchbot-lock-pro",
        "brand": "SwitchBot",
        "brand_icon": "/assets/img/brands/switchbot.svg",
        "name_zh": "SwitchBot Lock Pro",
        "name_en": "SwitchBot Lock Pro",
        "category_zh": "SwitchBot · 金属快装与双供电后装标杆",
        "category_en": "SwitchBot · Aluminum Quick-Mount Dual-Power Flagship",
        "philosophy_zh": "突破初代全塑料与单依靠背胶局限，引入全铝合金底板与螺栓锁紧机构，支持双电池回路不间断供电",
        "philosophy_en": "Overcomes polymer and adhesive limits by adopting aluminum quick-mount clamping and Dual Power Pack support",
        "dims": "120 × 59 × 83.9 mm",
        "mounting_zh": "保留原欧标锁芯，铝合金双夹片螺栓锁紧或高强度 3M VHB 背胶固定",
        "mounting_en": "Key-turn retrofit with dual aluminum clamp screws or 3M VHB adhesive",
        "compat_zh": "欧标双向离合锁芯、北美单向呆锁、英国椭圆锁芯",
        "compat_en": "Euro profile double-clutch cylinders, North American deadbolts, UK oval",
        "torque_zh": "≥ 1.6 N·m (提升高阻力锁体驱动能力)",
        "torque_en": "≥ 1.6 N·m (enhanced high-resistance mortise drive capacity)",
        "power_zh": "4 节 AA 电池 (或专属 USB-C 双锂电池包，标称 9-12 个月)",
        "power_en": "4x AA batteries (or optional USB-C Dual Power Pack, nominal 9-12 months)",
        "radio": "Matter over Thread (通过 Hub 2 桥接), BLE 5.0",
        "history_zh": [
            "<b>2022-01 (SwitchBot Lock 初代):</b> ABS 工程塑料外壳，开创多卡爪万能旋钮夹持架构",
            "<b>2024-03 (Lock Pro 首发):</b> 铝镁合金外壳，加入实体快速开锁键与微动自适应齿轮箱"
        ],
        "history_en": [
            "<b>2022-01 (SwitchBot Lock 1st Gen):</b> ABS polymer housing pioneering multi-adapter clamp system",
            "<b>2024-03 (Lock Pro Launch):</b> Aluminum-magnesium alloy body, Quick Key button, adaptive gearbox"
        ],
        "takeaways_zh": [
            "<b>高阻力锁体的扭矩支撑：</b>外装锁若单靠背胶，承受 1.5 N·m 扭矩时反作用力会导致背胶剪切蠕变，金属螺栓夹持锁芯是必须的工程冗余。",
            "<b>双回路不间断供电：</b>主副电池包分立设计可有效避免换电池期间智能锁离线或离合卡滞。",
            "<b>按键与旋钮双重应急：</b>保留大行程外旋钮在电子失效时徒手解脱，对安全性至关重要。"
        ],
        "takeaways_en": [
            "<b>Torque Anchorage Rigidity:</b> Shear creep occurs under 1.5 N·m when relying solely on tape; mechanical metal clamping is required.",
            "<b>Dual Circuit Uninterrupted Power:</b> Dual-battery isolated circuits eliminate offline states and clutch jams during battery swap.",
            "<b>Manual Emergency Override:</b> Preserving an oversized mechanical knob ensures manual escape during electronic failure."
        ],
        "source_url": "https://www.switch-bot.com/products/switchbot-lock-pro",
        "source_name": "SwitchBot Lock Pro Official Specifications & User Manual"
    },
    {
        "id": "loqed-touch",
        "brand": "LOQED",
        "brand_icon": "/assets/img/brands/loqed.svg",
        "name_zh": "LOQED Touch Smart Lock",
        "name_en": "LOQED Touch Smart Lock",
        "category_zh": "LOQED · 欧标换芯重载多点联动后装锁",
        "category_en": "LOQED · Heavy-Duty Multipoint Euro Cylinder Smart Lock",
        "philosophy_zh": "专为欧洲重载多点联动门锁打造，彻底淘汰物理钥匙孔，通过 SKG 3 星最高安全等级认证",
        "philosophy_en": "Engineered for heavy European multipoint mortise doors, 100% keyless with SKG 3-star high security rating",
        "dims": "内机: 284 × 60 × 29 mm; 外机: 51 × 51 × 11 mm",
        "mounting_zh": "替换原有欧标锁芯，安装一体化高强度防拔面板与电机总成",
        "mounting_en": "Replaces original Euro cylinder with integrated high-strength security escutcheon",
        "compat_zh": "欧洲 DIN 18251 标准多点联动插芯锁 (PZ 72/92 mm)",
        "compat_en": "European DIN 18251 multipoint mortise locks (PZ 72/92 mm)",
        "torque_zh": "≥ 2.0 N·m (专为驱动欧洲三点/五点多点联动锁体设计)",
        "torque_en": "≥ 2.0 N·m (engineered for European 3-point/5-point multipoint locks)",
        "power_zh": "8 节 AA 碱性电池 (标称续航 9-12 个月)",
        "power_en": "8x AA alkaline batteries (nominal 9-12 months)",
        "radio": "内置 Wi-Fi 2.4GHz, BLE 5.0",
        "history_zh": [
            "<b>2021-02 (LOQED Touch 首发):</b> 荷兰团队发布欧洲首款通过 SKG*** 认证的真正 100% 无物理钥匙智能门锁",
            "<b>2023-05 (固件多点扭矩自适应更新):</b> 动态感知锁体温差热胀冷缩阻力"
        ],
        "history_en": [
            "<b>2021-02 (LOQED Touch Launch):</b> Dutch team unveils first 100% keyless smart lock with SKG*** security certification",
            "<b>2023-05 (Firmware Multipoint Adaptation):</b> Dynamic current compensation for seasonal thermal door warping"
        ],
        "takeaways_zh": [
            "<b>多点锁的扭矩储备门槛：</b>驱动带上下天地钩与偏心防撬栓的欧洲入户门，峰值扭矩必须预留 ≥ 2.0 N·m，并配备 8 节电池供电。",
            "<b>面板一体化消除剪切应力：</b>将电机紧固于双通长螺栓连接的金属面板上，彻底消除后装锁单边扭力倾斜风险。",
            "<b>无钥匙应急后手方案：</b>彻底取消锁孔时，必须配备外置 9V 紧急供电触点与电容式备用跳密码。"
        ],
        "takeaways_en": [
            "<b>Multipoint Torque Overhead:</b> Driving multi-point locking pins requires ≥2.0 N·m peak torque and robust 8x AA power bank.",
            "<b>Integrated Escutcheon Structural Anchorage:</b> Bolting through the door prevents torque reaction tilt inherent in adhesive retrofit units.",
            "<b>Keyless Emergency Fallback:</b> Eliminating keys requires external 9V jump-start terminals and failsafe capacitive bypass."
        ],
        "source_url": "https://loqed.com/en/loqed-touch-smart-lock/",
        "source_name": "LOQED Touch Official Technical Datasheet & SKG Certificate"
    }
]

for p in products:
    pid = p['id']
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

<div style="background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px; padding: 10px 14px; margin-bottom: 20px; font-size: 0.84rem;">
  📊 查阅 2022 年横向对比历史数据（含尺寸对比图、锁芯兼容矩阵与续航条形图）：
  <a href="/zh/competitors#tedee-2022-snapshot" style="color: #2563eb; text-decoration: underline; font-weight: 600; margin-left: 6px;">
    查看 2022 竞品横向对比快照 →
  </a>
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
    {''.join(f'<li>{t}</li>' for t in p['takeaways_zh'])}
  </ul>
</div>

<div style="padding: 12px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  官方技术出处： <a href="{p['source_url']}" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">{p['source_name']} ↗</a>
</div>
"""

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

<div style="background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px; padding: 10px 14px; margin-bottom: 20px; font-size: 0.84rem;">
  📊 View 2022 Cross-Benchmark Historical Snapshot (Dimensions, Compatibility Matrix, Battery Life):
  <a href="/en/competitors#tedee-2022-snapshot" style="color: #2563eb; text-decoration: underline; font-weight: 600; margin-left: 6px;">
    View 2022 Benchmark Snapshot &rarr;
  </a>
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
    {''.join(f'<li>{t}</li>' for t in p['takeaways_en'])}
  </ul>
</div>

<div style="padding: 12px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  Official Source: <a href="{p['source_url']}" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">{p['source_name']} &nearr;</a>
</div>
"""
    with open(f"content/pages/zh/competitors-{pid}.md", "w", encoding="utf-8") as f:
        f.write(zh_content)
    with open(f"content/pages/en/competitors-{pid}.md", "w", encoding="utf-8") as f:
        f.write(en_content)

print("Generated subpages for SwitchBot Lock Pro and LOQED Touch!")
