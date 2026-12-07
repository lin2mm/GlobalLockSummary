import json
import re

with open('content/catalog/timeline.json', 'r', encoding='utf-8') as f:
    brands = json.load(f)

# English translation dictionary for notes & values
TRANS = {
    "4x AA 电池": "4x AA batteries",
    "4x AA 碱性电池": "4x AA alkaline batteries",
    "4x AA 电池 · Radio: BLE 4.0": "4x AA batteries · Radio: BLE 4.0",
    "4x AA 电池 · Radio: BLE 5.0, Zigbee (内部测试), Apple HomeKit 原生芯片": "4x AA batteries · Radio: BLE 5.0, Zigbee (field test), Apple HomeKit co-processor",
    "内置 Power Pack 可充电锂电池包 (USB-C)": "Built-in rechargeable Li-ion Power Pack (USB-C)",
    "内置 Wi-Fi (无需网桥), BLE 5.0": "Built-in Wi-Fi (no bridge required), BLE 5.0",
    "Power Pack 可充电锂电池包 (USB-C)": "Power Pack rechargeable Li-ion battery pack (USB-C)",
    "Matter over Thread, 内置 Wi-Fi, BLE 5.0": "Matter over Thread, Built-in Wi-Fi, BLE 5.0",
    "内置一体化锂离子可充电电池 (磁吸接口)": "Built-in rechargeable Li-ion battery (magnetic dock)",
    "Thread, Matter, Wi-Fi, BLE 5.0": "Thread, Matter, Wi-Fi, BLE 5.0",
    "内置锂聚合物可充电电池 (3000mAh, 磁吸充电)": "Built-in rechargeable Li-Po battery (3000mAh, magnetic dock)",
    "BLE 5.0 (支持桥接 Wi-Fi)": "BLE 5.0 (supports bridge to Wi-Fi)",
    "3x CR123A 一次性锂电池": "3x CR123A primary lithium batteries",
    "BLE 5.0": "BLE 5.0",
    "BLE 5.0, 支持外挂 Wi-Fi 桥接": "BLE 5.0, external Wi-Fi bridge support",
    "4x AA 碱性电池": "4x AA alkaline batteries",
    "BLE 4.2, Apple HomeKit, DoorSense 门磁": "BLE 4.2, Apple HomeKit, DoorSense sensor",
    "可充电定制锂电池包 (USB-C, 双电芯)": "Rechargeable custom Li-ion battery pack (USB-C, dual cell)",
    "内置 Wi-Fi 2.4GHz, BLE 5.3, 支持 Matter over Thread": "Built-in Wi-Fi 2.4GHz, BLE 5.3, Matter over Thread",
    "4x CR123A 锂电池 (分体双回路)": "4x CR123A lithium batteries (split dual circuit)",
    "BLE 4.0 / Z-Wave": "BLE 4.0 / Z-Wave",
    "4x CR123A 锂电池": "4x CR123A lithium batteries",
    "BLE 4.2 / Z-Wave Plus / Zigbee 3.0 / Apple HomeKit (分硬件型号)": "BLE 4.2 / Z-Wave Plus / Zigbee 3.0 / Apple HomeKit (dedicated hardware SKUs)",
    "110 × 60 × 49 mm (含原装旋钮总成)": "110 × 60 × 49 mm (including original knob assembly)",
    "58 × 58 × 54 mm (主体圆柱体净尺寸，不含外饰圈)": "58 × 58 × 54 mm (net cylinder body, excluding trim ring)",
    "45 × 45 × 45 mm (净圆柱体)": "45 × 45 × 45 mm (net cylindrical body)",
    "57 × 63 × 67 mm (ABS外壳+机械旋钮)": "57 × 63 × 67 mm (ABS housing + mechanical knob)",
    "57 × 63 × 67 mm (同上一代外形)": "57 × 63 × 67 mm (same form factor as previous generation)",
    "53 × 146 × 46 mm (修长椭圆铝合金机身)": "53 × 146 × 46 mm (elongated oval aluminum alloy chassis)",
    "53 × 146 × 46 mm (沿用 L1 外观架构)": "53 × 146 × 46 mm (maintains L1 chassis architecture)",
    "66 × 66 × 66 mm (圆柱体带倒角)": "66 × 66 × 66 mm (cylindrical with bevel)",
    "60 × 60 × 65 mm (圆柱体阳极氧化铝)": "60 × 60 × 65 mm (anodized aluminum cylinder)",
    "Nuki Press Release (Nov 2023) [注: 固件 Matter 1.2 认证于 2024 初全面推送]": "Nuki Press Release (Nov 2023) [Note: Matter 1.2 firmware rolled out in early 2024]",
    "Tedee Official Press & GERDA Announcement (Jun 2020) [注: Apple HomeKit 固件于 2021 上半年获得官方认证推送]": "Tedee Official Press & GERDA Announcement (Jun 2020) [Note: Apple HomeKit firmware officially certified in H1 2021]",
    "Yale Home Europe Press & Linus Launch (Oct 2020) [注: 2020 柏林 IFA 期间首发展示]": "Yale Home Europe Press & Linus Launch (Oct 2020) [Note: Unveiled during IFA Berlin 2020]",
    "Danalock Poly-Control ApS Product Launch (Jan 2015) [注: 北美 CES 2015 首发]": "Danalock Poly-Control ApS Product Launch (Jan 2015) [Note: Debuted at CES 2015]"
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
        out.append("    本时间线收录全球后装智能锁主流品牌（Nuki、Tedee、Yale、Danalock）自初代至今的全部核心迭代产品。上市时间均核对品牌官方新闻稿、IFA/CES 展会发布公告及一手 FCC ID 档案。所有尺寸标称标注测量基准；无官方实验室测试工况的扭矩统一标为“待核”。\n")
        out.append("  </div>\n")
        out.append("</div>\n\n")
        out.append("## 品牌代际演进图谱\n\n")
        out.append("```\n")
        out.append("2015-2016 ─── [Danalock V2] ── [Nuki 1.0 (Kickstarter)]\n")
        out.append("2017-2018 ─── [Danalock V3] ── [Nuki 2.0 (Zigbee/HomeKit)]\n")
        out.append("2020-2021 ─── [Tedee PRO]   ── [Yale Linus L1] ── [Nuki 3.0 Pro]\n")
        out.append("2023-2024 ─── [Nuki 4.0 Pro] ── [Tedee GO]    ── [Yale Linus L2] ── [Tedee GO2 (Matter)]\n")
        out.append("2024-2025 ─── [Nuki Ultra (专配无刷锁芯)] ── 行业向微型化、内置无刷电机与 Matter-over-Thread 全面升级\n")
        out.append("```\n\n")
        out.append("## 逐品牌详细代际演进与技术参数\n\n")
    else:
        out.append("# Smart Lock Iteration & Launch Timeline\n\n")
        out.append("<div class=\"reliability-banner\" style=\"background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 16px; margin-bottom: 24px;\">\n")
        out.append("  <div style=\"font-weight: 700; color: #0f172a; margin-bottom: 6px;\">📚 Data Sources & Verification Standard</div>\n")
        out.append("  <div style=\"font-size: 0.88rem; color: #334155; line-height: 1.6;\">\n")
        out.append("    This timeline documents all major iterations of premier global retrofit smart locks (Nuki, Tedee, Yale, Danalock) from their initial generations to current flagships. Launch dates are verified against first-party press releases, IFA/CES announcements, and FCC ID filings. Dimensions specify physical measurement benchmarks. Torques lacking formal laboratory test conditions are explicitly marked as \"Pending verification\".\n")
        out.append("  </div>\n")
        out.append("</div>\n\n")
        out.append("## Brand Iteration Roadmap\n\n")
        out.append("```\n")
        out.append("2015-2016 ─── [Danalock V2] ── [Nuki 1.0 (Kickstarter)]\n")
        out.append("2017-2018 ─── [Danalock V3] ── [Nuki 2.0 (Zigbee/HomeKit)]\n")
        out.append("2020-2021 ─── [Tedee PRO]   ── [Yale Linus L1] ── [Nuki 3.0 Pro]\n")
        out.append("2023-2024 ─── [Nuki 4.0 Pro] ── [Tedee GO]    ── [Yale Linus L2] ── [Tedee GO2 (Matter)]\n")
        out.append("2024-2025 ─── [Nuki Ultra (Brushless Cylinder)] ── Industry transitioning to miniaturization & Matter-over-Thread\n")
        out.append("```\n\n")
        out.append("## Detailed Brand Generations & Specifications\n\n")

    for brand in brands:
        b_name = brand['brand']
        out.append(f"### {b_name}\n\n")

        # Table header
        out.append("<table class=\"data-table\" style=\"width: 100%; border-collapse: collapse; margin-bottom: 24px;\">\n")
        out.append("  <thead>\n")
        out.append("    <tr style=\"background: #0f172a; color: #ffffff; text-align: left;\">\n")
        if lang == 'zh':
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">产品代际</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">上市时间</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">后装类型</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">尺寸口径</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">标称扭矩与测试工况</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">供电与无线协议</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">关键迭代改进</th>\n")
        else:
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Generation</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Release Date</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Mounting Type</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Dimensions Benchmark</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Nominal Torque & Condition</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Power & Protocol</th>\n")
            out.append("      <th style=\"padding: 10px; border: 1px solid #334155;\">Key Architectural Evolution</th>\n")
        out.append("    </tr>\n")
        out.append("  </thead>\n")
        out.append("  <tbody>\n")

        for gen in brand['generations']:
            m_name = gen['name']
            launch = gen['release']
            m_type = gen['mountingType'][lang]
            dims = gen['dimensionsMm'] if lang == 'zh' else translate_str(gen['dimensionsMm'])
            t_spec = f"{gen['torque']} ({gen['torqueCondition'][lang]})"
            power = gen['power'] if lang == 'zh' else translate_str(gen['power'])
            radio = gen['connectivity'] if lang == 'zh' else translate_str(gen['connectivity'])
            changes = gen['keyChanges'][lang]

            subpage = ""
            if "Ultra" in m_name:
                subpage = "competitors-nuki-ultra"
            elif "Tedee PRO" in m_name:
                subpage = "competitors-tedee-pro"
            elif "Linus L2" in m_name:
                subpage = "competitors-yale-linus-l2"
            elif "Danalock V3" in m_name:
                subpage = "competitors-danalock-v3"
            elif "Tedee GO" in m_name:
                subpage = "competitors-tedee-go"
            elif "3.0 Pro" in m_name:
                subpage = "competitors-nuki-3"
            elif "4.0 Pro" in m_name:
                subpage = "competitors-nuki-4-pro"

            name_html = f"<b>{m_name}</b>"
            if subpage:
                name_html += f"<br><a href=\"/{lang}/{subpage}\" style=\"font-size: 0.76rem; color: #2563eb; text-decoration: underline;\">{'[查看独立子页 →]' if lang == 'zh' else '[View Sub-page &rarr;]'}</a>"

            out.append("    <tr style=\"border-bottom: 1px solid #e2e8f0; font-size: 0.85rem;\">\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{name_html}</td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\"><span style=\"background: #e0f2fe; color: #0369a1; padding: 2px 6px; border-radius: 4px; font-weight: 600;\">{launch}</span></td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{m_type}</td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{dims}</td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{t_spec}</td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{power}<br><span style=\"color: #64748b;\">{radio}</span></td>\n")
            out.append(f"      <td style=\"padding: 8px; border: 1px solid #e2e8f0;\">{changes}</td>\n")
            out.append("    </tr>\n")
        out.append("  </tbody>\n")
        out.append("</table>\n\n")

        # Add timeline cards
        for gen in brand['generations']:
            m_name = gen['name']
            launch = gen['release']
            source = gen['releaseSource'] if lang == 'zh' else translate_str(gen['releaseSource'])
            dims = gen['dimensionsMm'] if lang == 'zh' else translate_str(gen['dimensionsMm'])
            m_type = gen['mountingType'][lang]
            power = gen['power'] if lang == 'zh' else translate_str(gen['power'])
            radio = gen['connectivity'] if lang == 'zh' else translate_str(gen['connectivity'])
            changes = gen['keyChanges'][lang]
            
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

