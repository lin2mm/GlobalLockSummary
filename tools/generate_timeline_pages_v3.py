import json
import re

with open('content/catalog/timeline.json', 'r', encoding='utf-8') as f:
    brands = json.load(f)

# English translation dictionary for notes & values
TRANS = {
    "4x AA 碱性电池": "4x AA alkaline batteries",
    "4x AA 电池 · Radio: BLE 4.0": "4x AA batteries · Radio: BLE 4.0",
    "4x AA 电池 · Radio: BLE 5.0, Zigbee (内部测试), Apple HomeKit 原生芯片": "4x AA batteries · Radio: BLE 5.0, Zigbee (field test), Apple HomeKit co-processor",
    "内置 Power Pack 可充电锂电池包 (USB-C) · Radio: 内置 Wi-Fi (无需网桥), BLE 5.0": "Built-in Power Pack rechargeable Li-ion battery (USB-C) · Radio: Built-in Wi-Fi (no bridge), BLE 5.0",
    "Power Pack 可充电锂电池包 (USB-C) · Radio: Matter over Thread, 内置 Wi-Fi, BLE 5.0": "Power Pack rechargeable Li-ion battery pack (USB-C) · Radio: Matter over Thread, Built-in Wi-Fi, BLE 5.0",
    "内置一体化锂离子可充电电池 (磁吸接口) · Radio: Thread, Matter, Wi-Fi, BLE 5.0": "Built-in rechargeable Li-ion battery (magnetic dock) · Radio: Thread, Matter, Wi-Fi, BLE 5.0",
    "内置锂聚合物可充电电池 (3000mAh, 磁吸充电) · Radio: BLE 5.0 (支持桥接 Wi-Fi)": "Built-in rechargeable Li-Po battery (3000mAh, magnetic dock) · Radio: BLE 5.0 (bridgeable to Wi-Fi)",
    "3x CR123A 一次性锂电池 · Radio: BLE 5.0": "3x CR123A primary lithium batteries · Radio: BLE 5.0",
    "3x CR123A 一次性锂电池 · Radio: BLE 5.0, 支持外挂 Wi-Fi 桥接": "3x CR123A primary lithium batteries · Radio: BLE 5.0, external Wi-Fi bridge support",
    "4x AA 碱性电池 · Radio: BLE 4.2, Apple HomeKit, DoorSense 门磁": "4x AA alkaline batteries · Radio: BLE 4.2, Apple HomeKit, DoorSense sensor",
    "可充电定制锂电池包 (USB-C, 双电芯) · Radio: 内置 Wi-Fi 2.4GHz, BLE 5.3, 支持 Matter over Thread": "Rechargeable custom Li-ion battery pack (USB-C, dual cell) · Radio: Built-in Wi-Fi 2.4GHz, BLE 5.3, Matter over Thread",
    "4x CR123A 锂电池 (分体双回路) · Radio: BLE 4.0 / Z-Wave": "4x CR123A lithium batteries (split dual circuit) · Radio: BLE 4.0 / Z-Wave",
    "4x CR123A 锂电池 · Radio: BLE 4.2 / Z-Wave Plus / Zigbee 3.0 / Apple HomeKit (分硬件型号)": "4x CR123A lithium batteries · Radio: BLE 4.2 / Z-Wave Plus / Zigbee 3.0 / Apple HomeKit (dedicated hardware SKUs)",
    "4x AA 碱性电池 · Radio: BLE 4.0 (支持外挂 Wi-Fi Connect 桥接器)": "4x AA alkaline batteries · Radio: BLE 4.0 (supports external Wi-Fi Connect bridge)",
    "4x AA 碱性电池 · Radio: BLE 4.2, 独立 HomeKit 芯片, DoorSense": "4x AA alkaline batteries · Radio: BLE 4.2, dedicated HomeKit co-processor, DoorSense",
    "4x AA 碱性电池 · Radio: BLE 4.2, Z-Wave Plus / Zigbee 模块可选": "4x AA alkaline batteries · Radio: BLE 4.2, modular Z-Wave Plus / Zigbee",
    "2x CR123A 锂电池 · Radio: 内置 Wi-Fi (无需桥接器), BLE 5.0": "2x CR123A lithium batteries · Radio: Built-in Wi-Fi (no bridge required), BLE 5.0",
    "110 × 60 × 49 mm (含原装旋钮总成)": "110 × 60 × 49 mm (including original knob assembly)",
    "58 × 58 × 54 mm (主体圆柱体净尺寸，不含外饰圈)": "58 × 58 × 54 mm (net cylinder body, excluding trim ring)",
    "45 × 45 × 45 mm (净圆柱体)": "45 × 45 × 45 mm (net cylindrical body)",
    "57 × 63 × 67 mm (ABS外壳+机械旋钮)": "57 × 63 × 67 mm (ABS housing + mechanical knob)",
    "57 × 63 × 67 mm (同上一代外形)": "57 × 63 × 67 mm (same form factor as previous generation)",
    "53 × 146 × 46 mm (修长椭圆铝合金机身)": "53 × 146 × 46 mm (elongated oval aluminum alloy chassis)",
    "53 × 146 × 46 mm (沿用 L1 外观架构)": "53 × 146 × 46 mm (maintains L1 chassis architecture)",
    "66 × 66 × 66 mm (圆柱体带倒角)": "66 × 66 × 66 mm (cylindrical with bevel)",
    "60 × 60 × 65 mm (圆柱体阳极氧化铝)": "60 × 60 × 65 mm (anodized aluminum cylinder)",
    "86 × 86 × 56 mm (圆形金属机身)": "86 × 86 × 56 mm (circular metallic body)",
    "72 × 72 × 54 mm (紧凑型圆柱机身)": "72 × 72 × 54 mm (compact cylindrical chassis)",
    "58 mm (超紧凑圆柱体)": "58 mm (ultra-compact cylinder)",
    "45 mm (超小同轴机身)": "45 mm (ultra-small coaxial chassis)",
    "57 mm (底板宽 57 mm)": "57 mm (base plate width 57 mm)",
    "53 mm (纵向修长铝合金机身)": "53 mm (vertical elongated aluminum body)",
    "60 mm (圆柱体外径)": "60 mm (cylinder outer diameter)",
    "86 mm (圆形大旋钮外径)": "86 mm (outer diameter of circular knob)",
    "72 mm (较上一代体积缩减45%)": "72 mm (volume reduced by 45% vs Gen 3)",
    "2.05 N·m (转速 18.5 rpm / 堵转峰值)": "2.05 N·m (at 18.5 rpm / stall peak)",
    "2.05 N·m (同 Ultra 电机配置)": "2.05 N·m (same motor assembly as Ultra)",
    "2.05 N·m (同 Ultra 动力总成)": "2.05 N·m (same powertrain as Ultra)",
    "2.05 N·m (同上一代)": "2.05 N·m (same as previous gen)",
    "1.8 N·m (转速 24 rpm / 堵转峰值)": "1.8 N·m (at 24 rpm / stall peak)",
    "1.6 N·m (同 PRO 电机总成)": "1.6 N·m (same motor assembly as PRO)",
    "1.6 N·m (优化静音齿轮系)": "1.6 N·m (optimized silent geartrain)",
    "1.5 N·m (标称峰值)": "1.5 N·m (nominal peak)",
    "1.5 N·m (提升高阻力锁体驱动能力)": "1.5 N·m (enhanced high-resistance mortise drive capacity)",
    "1.5 N·m (转速 12 rpm)": "1.5 N·m (at 12 rpm)",
    "1.5 N·m (同 V2 动力规格)": "1.5 N·m (same torque spec as V2)",
    "待核 (未公布标准实验室工况值)": "Pending verification (standard lab conditions not published)",
    "未公布标准实验室工况值": "Standard laboratory test conditions not published",
    "待核 (官方仅标称适用北美标准锁)": "Pending verification (rated for North American standard deadbolts)",
    "插钥匙旋转 (Key-turn)": "Key-turn retrofit",
    "专配锁芯 (Dedicated Euro Cylinder Replacement)": "Dedicated Euro Cylinder Replacement",
    "插钥匙 (Key-turn) / 专配锁芯": "Key-turn / Dedicated Euro Cylinder",
    "插钥匙旋转 (Key-turn, 专配 adapter 卡扣)": "Key-turn retrofit (dedicated adapter snap-on)",
    "插钥匙旋转 (Key-turn / Euro profile)": "Key-turn retrofit (Euro profile)",
    "专配锁芯 / 拨叉直连 (Tailpiece direct)": "Dedicated Cylinder / Direct Tailpiece",
    "拨叉旋转 (Tailpiece retrofit)": "Tailpiece retrofit",
    "Nuki Press Release (Nov 2023) [注: 固件 Matter 1.2 认证于 2024 初全面推送]": "Nuki Press Release (Nov 2023) [Note: Matter 1.2 firmware rolled out in early 2024]",
    "Tedee Official Press & GERDA Announcement (Jun 2020) [注: Apple HomeKit 固件于 2021 上半年获得官方认证推送]": "Tedee Official Press & GERDA Announcement (Jun 2020) [Note: Apple HomeKit firmware officially certified in H1 2021]",
    "Yale Home Europe Press & Linus Launch (Oct 2020) [注: 2020 柏林 IFA 期间首发展示]": "Yale Home Europe Press & Linus Launch (Oct 2020) [Note: Unveiled during IFA Berlin 2020]",
    "Danalock Poly-Control ApS Product Launch (Jan 2015) [注: 北美 CES 2015 首发]": "Danalock Poly-Control ApS Product Launch (Jan 2015) [Note: Debuted at CES 2015]",
    "August Home Official Press Release (May 2014) [注: 2014 上半年由 Yves Béhar 操刀发布]": "August Home Official Press Release (May 2014) [Note: Designed by Yves Béhar, released in H1 2014]",
    "August Home Announcement (Oct 2015) [注: 伴随 August Doorbell Cam 同步推出]": "August Home Announcement (Oct 2015) [Note: Launched alongside August Doorbell Cam]"
}

def translate_str(s):
    if not s:
        return s
    return TRANS.get(s, s)

for lang in ['zh', 'en']:
    out = []
    if lang == 'zh':
        out.append("# 智能锁代际演进与上市时间线 (Competitors Evolution Timeline)\n\n")
        out.append("<div class=\"reliability-banner\" style=\"background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 16px; margin-bottom: 24px;\">\n")
        out.append("  <div style=\"font-weight: 700; color: #0f172a; margin-bottom: 6px;\">📚 数据来源与验证口径说明</div>\n")
        out.append("  <div style=\"font-size: 0.88rem; color: #334155; line-height: 1.6;\">\n")
        out.append("    本时间线收录全球后装智能锁主流品牌（Nuki、Tedee、Yale、Danalock、August）自初代至今的全部核心迭代产品。上市时间均核对品牌官方新闻稿、IFA/CES 展会发布公告及一手 FCC ID 档案。所有尺寸标称标注测量基准；无官方实验室测试工况的扭矩统一标为“待核”。\n")
        out.append("  </div>\n")
        out.append("</div>\n\n")
        out.append("## 品牌代际演进图谱\n\n")
        out.append("```\n")
        out.append("2014-2015 ─── [August Smart Lock] ── [Danalock V2] ── [Nuki Combo 1.0 (Kickstarter)]\n")
        out.append("2017-2018 ─── [August Pro 3rd]   ── [Danalock V3] ── [Nuki 2.0 (Zigbee/HomeKit)]\n")
        out.append("2020-2021 ─── [August Wi-Fi 4th] ── [Tedee PRO]   ── [Yale Linus L1] ── [Nuki 3.0 Pro]\n")
        out.append("2023-2024 ─── [Nuki 4.0 Pro]     ── [Tedee GO]    ── [Yale Linus L2] ── [Tedee GO2 (Matter)]\n")
        out.append("2024-2025 ─── [Nuki Ultra (专配无刷锁芯)] ── 行业向微型化、内置无刷电机与 Matter-over-Thread 全面升级\n")
        out.append("```\n\n")
        out.append("## 逐品牌详细代际演进与技术参数\n\n")
    else:
        out.append("# Smart Lock Iteration & Launch Timeline\n\n")
        out.append("<div class=\"reliability-banner\" style=\"background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 16px; margin-bottom: 24px;\">\n")
        out.append("  <div style=\"font-weight: 700; color: #0f172a; margin-bottom: 6px;\">📚 Data Sources & Verification Standard</div>\n")
        out.append("  <div style=\"font-size: 0.88rem; color: #334155; line-height: 1.6;\">\n")
        out.append("    This timeline documents all major iterations of premier global retrofit smart locks (Nuki, Tedee, Yale, Danalock, August) from their initial generations to current flagships. Launch dates are verified against first-party press releases, IFA/CES announcements, and FCC ID filings. Dimensions specify physical measurement benchmarks. Torques lacking formal laboratory test conditions are explicitly marked as \"Pending verification\".\n")
        out.append("  </div>\n")
        out.append("</div>\n\n")
        out.append("## Brand Iteration Roadmap\n\n")
        out.append("```\n")
        out.append("2014-2015 ─── [August Smart Lock] ── [Danalock V2] ── [Nuki Combo 1.0 (Kickstarter)]\n")
        out.append("2017-2018 ─── [August Pro 3rd]   ── [Danalock V3] ── [Nuki 2.0 (Zigbee/HomeKit)]\n")
        out.append("2020-2021 ─── [August Wi-Fi 4th] ── [Tedee PRO]   ── [Yale Linus L1] ── [Nuki 3.0 Pro]\n")
        out.append("2023-2024 ─── [Nuki 4.0 Pro]     ── [Tedee GO]    ── [Yale Linus L2] ── [Tedee GO2 (Matter)]\n")
        out.append("2024-2025 ─── [Nuki Ultra (Brushless Cylinder)] ── Industry transitioning to miniaturization & Matter-over-Thread\n")
        out.append("```\n\n")
        out.append("## Detailed Brand Generations & Specifications\n\n")

    for brand in brands:
        b_name = brand['brand_name']
        b_id = brand['brand_id']
        b_country = brand['country'] if lang == 'zh' else ("Austria" if "奥地利" in brand['country'] else ("Poland" if "波兰" in brand['country'] else ("Sweden" if "瑞典" in brand['country'] else ("Denmark" if "丹麦" in brand['country'] else "USA"))))
        
        out.append(f"### {b_name} ({b_country})\n\n")

        # Table header
        out.append("<table class=\"data-table\" style=\"width: 100%; border-collapse: collapse; margin-bottom: 24px;\">\n")
        out.append("  <thead>\n")
        out.append("    <tr style=\"background: #0f172a; color: #ffffff; text-align: left;\">\n")
        if lang == 'zh':
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">产品代际</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">上市时间</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">后装类型</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">机身宽度/外径</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">标称扭矩</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">供电与无线协议</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">关键迭代改进</th>\n")
        else:
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Generation</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Release Date</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Mounting Type</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Body Width / Dia</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Nominal Torque</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Power & Protocol</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Key Architectural Evolution</th>\n")
        out.append("    </tr>\n")
        out.append("  </thead>\n")
        out.append("  <tbody>\n")

        for gen in brand['generations']:
            m_name = gen['model_name']
            launch = gen['launch_date']
            m_type = gen['mounting_type'] if lang == 'zh' else translate_str(gen['mounting_type'])
            d_bench = gen['dimensions_benchmark'] if lang == 'zh' else translate_str(gen['dimensions_benchmark'])
            t_spec = gen['torque_spec'] if lang == 'zh' else translate_str(gen['torque_spec'])
            power = gen['power_source'] if lang == 'zh' else translate_str(gen['power_source'])
            radio = gen['connectivity']
            changes = gen['key_changes_zh'] if lang == 'zh' else gen['key_changes_en']
            subpage = gen.get('subpage_slug')

            name_html = f"<b>{m_name}</b>"
            if subpage:
                name_html += f"<br><a href=\"/{lang}/{subpage}\" style=\"font-size: 0.76rem; color: #2563eb; text-decoration: underline;\">{'[查看独立子页 →]' if lang == 'zh' else '[View Sub-page &rarr;]'}</a>"

            out.append("    <tr style=\"border-bottom: 1px solid #e2e8f0; font-size: 0.85rem;\">\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{name_html}</td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\"><span style=\"background: #e0f2fe; color: #0369a1; padding: 2px 6px; border-radius: 4px; font-weight: 600;\">{launch}</span></td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{m_type}</td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{d_bench}</td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{t_spec}</td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{power}<br><span style=\"color: #64748b;\">{radio}</span></td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{changes}</td>\n")
            out.append("    </tr>\n")
        out.append("  </tbody>\n")
        out.append("</table>\n\n")

        # Add timeline cards
        for gen in brand['generations']:
            m_name = gen['model_name']
            launch = gen['launch_date']
            source = gen['source'] if lang == 'zh' else translate_str(gen['source'])
            dims = gen['dimensions'] if lang == 'zh' else translate_str(gen['dimensions'])
            m_type = gen['mounting_type'] if lang == 'zh' else translate_str(gen['mounting_type'])
            power = gen['power_source'] if lang == 'zh' else translate_str(gen['power_source'])
            radio = gen['connectivity']
            changes = gen['key_changes_zh'] if lang == 'zh' else gen['key_changes_en']
            
            out.append(f"<div style=\"border-left: 4px solid #3b82f6; background: #ffffff; padding: 14px 18px; margin-bottom: 16px; box-shadow: 0 1px 3px rgba(0,0,0,0.05); border-radius: 0 8px 8px 0;\">\n")
            out.append(f"  <div style=\"display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 6px;\">\n")
            out.append(f"    <span style=\"font-weight: 700; color: #1e3a8a; font-size: 1.05rem;\">{m_name}</span>\n")
            out.append(f"    <span style=\"font-size: 0.82rem; color: #0284c7; font-weight: 600;\">{'上市年月: ' if lang == 'zh' else 'Launch: '}{launch}</span>\n")
            out.append(f"  </div>\n")
            out.append(f"  <div style=\"font-size: 0.82rem; color: #475569; margin-bottom: 8px;\"><b>{'官方来源: ' if lang == 'zh' else 'Source: '}</b>{source}</div>\n")
            out.append(f"  <ul style=\"margin: 0; padding-left: 20px; font-size: 0.85rem; color: #334155; line-height: 1.6;\">\n")
            out.append(f"    <li><b>{'后装类型: ' if lang == 'zh' else 'Mounting: '}</b>{m_type}</li>\n")
            out.append(f"    <li><b>{'尺寸规格: ' if lang == 'zh' else 'Dimensions: '}</b>{dims}</li>\n")
            out.append(f"    <li><b>{'供电: ' if lang == 'zh' else 'Power: '}</b>{power} &middot; <b>Radio: </b>{radio}</li>\n")
            out.append(f"    <li><b>{'演进亮点: ' if lang == 'zh' else 'Key Evolution: '}</b>{changes}</li>\n")
            out.append(f"  </ul>\n")
            out.append(f"</div>\n\n")

    out_file = f"content/pages/{lang}/competitors-timeline.md"
    with open(out_file, 'w', encoding='utf-8') as f:
        content = "".join(out)
        if lang == 'en':
            # Check for any lingering CJK
            cjk_pattern = re.compile(r'[\u4e00-\u9fff]')
            cjk_chars = cjk_pattern.findall(content)
            if cjk_chars:
                print(f"WARNING: CJK chars found in {out_file}: {set(cjk_chars)}")
            else:
                print(f"PERFECT: Zero CJK in {out_file}")
        f.write(content)
    print(f"Generated {out_file}")

