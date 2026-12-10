import json
import re

with open('content/catalog/timeline.json', 'r', encoding='utf-8') as f:
    brands = json.load(f)

for lang in ['zh', 'en']:
    out = []
    if lang == 'zh':
        out.append("# 智能锁代际演进与上市时间线 (Competitors Evolution Timeline)\n\n")
        out.append("<div class=\"reliability-banner\" style=\"background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 16px; margin-bottom: 24px;\">\n")
        out.append("  <div style=\"font-weight: 700; color: #0f172a; margin-bottom: 6px;\">📚 数据来源与验证口径说明</div>\n")
        out.append("  <div style=\"font-size: 0.88rem; color: #334155; line-height: 1.6;\">\n")
        out.append("    本时间线收录全球后装智能锁主流品牌自初代至今的全部核心迭代产品。上市时间均核对品牌官方新闻稿、IFA/CES 展会发布公告及一手 FCC ID 档案。所有尺寸标称标注测量基准；无官方实验室测试工况的扭矩统一标为“待核”。分为<b>欧标核心后装专区</b>与<b>北美呆锁独立专区</b>（北美锁体标准与欧洲不同，不得混排对比）。\n")
        out.append("  </div>\n")
        out.append("</div>\n\n")
        out.append("## 品牌代际演进图谱 (按区划分)\n\n")
        out.append("```\n")
        out.append("【欧标及全球后装主流演进】\n")
        out.append("2015-2016 ─── [Danalock V2] ── [Nuki 1.0 (Kickstarter)]\n")
        out.append("2017-2018 ─── [Danalock V3] ── [Nuki 2.0 (Zigbee/HomeKit)]\n")
        out.append("2020-2021 ─── [Tedee PRO]   ── [Yale Linus L1] ── [Nuki 3.0 Pro] ── [LOQED Touch]\n")
        out.append("2022-2023 ─── [SwitchBot Lock] ── [Tedee GO]   ── [Nuki 4.0 Pro]\n")
        out.append("2024-2025 ─── [Nuki Ultra (专配无刷锁芯)] ── [Tedee GO2 (Matter)] ── [SwitchBot Lock Pro] ── [Yale Linus L2]\n")
        out.append("\n【北美 ANSI/BHMA 呆锁专用后装演进 (锁体标准与欧洲不同)】\n")
        out.append("2014-2015 ─── [August Smart Lock 1st (Yves Béhar 设计)]\n")
        out.append("2017-2018 ─── [August Smart Lock Pro 3rd]\n")
        out.append("2020-2021 ─── [August Wi-Fi Smart Lock 4th] ── [Level Bolt 隐形机芯]\n")
        out.append("```\n\n")
    else:
        out.append("# Smart Lock Iteration & Launch Timeline\n\n")
        out.append("<div class=\"reliability-banner\" style=\"background: #f8fafc; border: 1.5px solid #cbd5e1; border-radius: 8px; padding: 16px; margin-bottom: 24px;\">\n")
        out.append("  <div style=\"font-weight: 700; color: #0f172a; margin-bottom: 6px;\">📚 Data Sources & Verification Standard</div>\n")
        out.append("  <div style=\"font-size: 0.88rem; color: #334155; line-height: 1.6;\">\n")
        out.append("    This timeline documents all major iterations of premier global retrofit smart locks from their initial generations to current flagships. Launch dates are verified against first-party press releases, IFA/CES announcements, and FCC ID filings. Dimensions specify physical measurement benchmarks. Torques lacking formal laboratory test conditions are explicitly marked as \"Pending verification\". Products are divided into <b>Euro Profile Retrofit</b> and <b>North American Deadbolt Retrofit</b> (standards differ and are not directly comparable).\n")
        out.append("  </div>\n")
        out.append("</div>\n\n")
        out.append("## Brand Iteration Roadmap (By Region & Mechanism)\n\n")
        out.append("```\n")
        out.append("[Euro Profile & Global Retrofit Evolution]\n")
        out.append("2015-2016 ─── [Danalock V2] ── [Nuki 1.0 (Kickstarter)]\n")
        out.append("2017-2018 ─── [Danalock V3] ── [Nuki 2.0 (Zigbee/HomeKit)]\n")
        out.append("2020-2021 ─── [Tedee PRO]   ── [Yale Linus L1] ── [Nuki 3.0 Pro] ── [LOQED Touch]\n")
        out.append("2022-2023 ─── [SwitchBot Lock] ── [Tedee GO]   ── [Nuki 4.0 Pro]\n")
        out.append("2024-2025 ─── [Nuki Ultra (Brushless Cylinder)] ── [Tedee GO2 (Matter)] ── [SwitchBot Lock Pro] ── [Yale Linus L2]\n")
        out.append("\n[North American ANSI/BHMA Deadbolt Retrofit (Standards Differ)]\n")
        out.append("2014-2015 ─── [August Smart Lock 1st (Yves Béhar design)]\n")
        out.append("2017-2018 ─── [August Smart Lock Pro 3rd]\n")
        out.append("2020-2021 ─── [August Wi-Fi Smart Lock 4th] ── [Level Bolt Concealed Motor]\n")
        out.append("```\n\n")

    for brand in brands:
        b_name = brand.get('brand_en', brand['brand']) if lang == 'en' and 'brand_en' in brand else brand['brand']
        b_note = brand.get('note', '') if lang == 'zh' else brand.get('noteEn', '')
        
        out.append(f"### {b_name}\n\n")
        if b_note:
            out.append(f"<div style=\"background: #fff7ed; border-left: 4px solid #ea580c; padding: 10px 14px; margin-bottom: 16px; font-size: 0.85rem; color: #9a3412;\"><b>{'标准差异提示: ' if lang == 'zh' else 'Standard Notice: '}</b>{b_note}</div>\n\n")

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
            m_name = gen['name'][lang] if isinstance(gen['name'], dict) else gen['name']
            launch = gen['release'][lang] if isinstance(gen['release'], dict) else gen['release']
            m_type = gen['mountingType'][lang] if isinstance(gen['mountingType'], dict) else gen['mountingType']
            dims = gen['dimensionsMm'][lang] if isinstance(gen['dimensionsMm'], dict) else gen['dimensionsMm']
            t_val = gen['torque'][lang] if isinstance(gen['torque'], dict) else gen['torque']
            t_cond = gen['torqueCondition'][lang] if isinstance(gen['torqueCondition'], dict) else gen['torqueCondition']
            t_spec = f"{t_val} ({t_cond})"
            power = gen['power'][lang] if isinstance(gen['power'], dict) else gen['power']
            radio = gen['connectivity'][lang] if isinstance(gen['connectivity'], dict) else gen['connectivity']
            changes = gen['keyChanges'][lang] if isinstance(gen['keyChanges'], dict) else gen['keyChanges']

            subpage = ""
            if "Ultra" in m_name:
                subpage = "competitors-nuki-smart-lock-ultra"
            elif "Tedee PRO" in m_name:
                subpage = "competitors-tedee-pro"
            elif "Linus L2" in m_name:
                subpage = "competitors-yale-linus-l2"
            elif "Danalock V3" in m_name:
                subpage = "competitors-danalock-v3"
            elif "Tedee GO2" in m_name:
                subpage = "competitors-tedee-go2"
            elif "Tedee GO" in m_name:
                subpage = "competitors-tedee-go"
            elif "3.0 Pro" in m_name or "3.0 / 3.0 Pro" in m_name:
                subpage = "competitors-nuki-3"
            elif "4.0 Pro" in m_name:
                subpage = "competitors-nuki-4-pro"

            name_html = f"<b>{m_name}</b>"
            if subpage:
                name_html += f"<br><a href=\"/{lang}/{subpage}\" target=\"_blank\" rel=\"noopener noreferrer\" style=\"font-size: 0.76rem; color: #2563eb; text-decoration: underline;\">{'[查看独立子页 ↗]' if lang == 'zh' else '[View Sub-page &nearr;]'}</a>"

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
            m_name = gen['name'][lang] if isinstance(gen['name'], dict) else gen['name']
            launch = gen['release'][lang] if isinstance(gen['release'], dict) else gen['release']
            source = gen['releaseSource'][lang] if isinstance(gen['releaseSource'], dict) else gen['releaseSource']
            dims = gen['dimensionsMm'][lang] if isinstance(gen['dimensionsMm'], dict) else gen['dimensionsMm']
            m_type = gen['mountingType'][lang] if isinstance(gen['mountingType'], dict) else gen['mountingType']
            power = gen['power'][lang] if isinstance(gen['power'], dict) else gen['power']
            radio = gen['connectivity'][lang] if isinstance(gen['connectivity'], dict) else gen['connectivity']
            changes = gen['keyChanges'][lang] if isinstance(gen['keyChanges'], dict) else gen['keyChanges']
            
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
            cjk_pattern = re.compile(r'[\u4e00-\u9fff]')
            cjk_chars = cjk_pattern.findall(content)
            if cjk_chars:
                print(f"WARNING: CJK chars found in {out_file}: {set(cjk_chars)}")
            else:
                print(f"PERFECT: Zero CJK in {out_file}")
        f.write(content)
    print(f"Generated {out_file}")

