import json
from html import escape

with open('content/catalog/retrofit-index.json') as f:
    tree = json.load(f)

def render_tree(lang='zh'):
    is_zh = (lang == 'zh')
    lines = []
    lines.append('<div class="retrofit-tree-wrap" style="max-width: 960px; margin: 0 auto; line-height: 1.6;">')
    lines.append(f'<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px 20px; margin-bottom: 24px;">')
    lines.append(f'<h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">{"🌳 改装设计全景索引导航树 (Retrofit Master Index)" if is_zh else "Retrofit Master Index Tree"}</h2>')
    lines.append(f'<p style="margin: 0; font-size: 0.88rem; color: #475569;">{"从机构定义、物理量测、动力电路到准入合规，涵盖智能锁后装工程的 9 大主干分支。叶子节点均附带置信度分级标签；未上线内容标记为“待建”。" if is_zh else "From kinematics and geometry to power sizing and regulatory compliance: 9 core branches covering smart lock retrofit engineering. Leaf nodes carry confidence badges; unreleased nodes are tagged Pending Build."}</p>')
    lines.append('</div>')

    # Color mapping for tiers
    tier_colors = {
        'A': '#15803d',
        'B': '#0284c7',
        'C': '#ca8a04',
        'D': '#d97706',
        'E': '#b45309'
    }

    for branch in tree:
        b_name = branch['name']['zh'] if is_zh else branch['name']['en']
        b_summary = branch['summary']['zh'] if is_zh else branch['summary']['en']
        b_status = branch['status']['zh'] if is_zh else branch['status']['en']
        b_tier = branch.get('tier', 'B')
        color = tier_colors.get(b_tier, '#475569')

        lines.append(f'<section class="retrofit-branch-card" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">')
        lines.append(f'<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">')
        lines.append(f'<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">{escape(b_name)}</h3>')
        lines.append(f'<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: {color}15; color: {color}; border: 1px solid {color}40;">{escape(b_status)} (Tier {b_tier})</span>')
        lines.append('</div>')

        lines.append(f'<div style="padding: 14px 16px;">')
        lines.append(f'<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>{"要点：" if is_zh else "Key Takeaway: "}</b>{escape(b_summary)}</p>')

        lines.append('<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">')
        for child in branch.get('children', []):
            c_name = child['name']['zh'] if is_zh else child['name']['en']
            c_status = child['status']['zh'] if is_zh else child['status']['en']
            c_tier = child.get('tier', 'B')
            c_color = tier_colors.get(c_tier, '#475569')
            link = child.get('link' if is_zh else 'linkEn')

            tag_html = f'<span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: {c_color}15; color: {c_color}; border: 1px solid {c_color}40; margin-left: 6px;">{escape(c_status)}</span>'

            if link:
                lines.append(f'<li style="line-height: 1.5;"><a href="{escape(link)}" style="color: #2563eb; text-decoration: underline; font-weight: 500;">{escape(c_name)}</a>{tag_html}</li>')
            else:
                lines.append(f'<li style="line-height: 1.5; color: #94a3b8;"><span style="color: #64748b;">{escape(c_name)}</span>{tag_html}</li>')

        lines.append('</ul>')
        lines.append('</div>')
        lines.append('</section>')

    # Machine readable download link
    lines.append(f'<div style="margin-top: 24px; padding: 12px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.82rem; color: #475569; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">')
    lines.append(f'<span>{"🤖 机器可读 JSON 数据镜像：" if is_zh else "Machine-readable JSON mirror: "} <a href="/data/retrofit-index.json" style="color: #2563eb; font-weight: 600; text-decoration: underline;">/data/retrofit-index.json</a></span>')
    lines.append(f'<span>{"分级规范：" if is_zh else "Tiering System: "} <a href="{("/zh" if is_zh else "/en")}/sources-confidence" style="color: #2563eb; font-weight: 600; text-decoration: underline;">{"5 级可信度体系 →" if is_zh else "5-Tier Framework &rarr;"}</a></span>')
    lines.append('</div>')

    lines.append('</div>')
    return "\n".join(lines)

zh_body = render_tree('zh')
en_body = render_tree('en')

zh_page = f"""---
title: "后装智能锁改装设计全景索引树 (Retrofit Master Index)"
description: "覆盖智能锁改装设计的 9 大核心主干索引：支持边界、锁型识别、几何量测、扭矩力学、电气动力、门框传感、无线生态与准入合规。"
layout: "default"
lang: "zh"
---

{zh_body}
"""

en_page = f"""---
title: "Retrofit Master Index Tree & Engineering Roadmap"
description: "Comprehensive 9-branch engineering index for smart lock retrofitting: feasibility scope, lock taxonomy, dimensional geometry, torque dynamics, power sizing, jamb sensing, wireless protocols, and market compliance."
layout: "default"
lang: "en"
---

{en_body}
"""

with open('content/pages/zh/retrofit-index.md', 'w') as f:
    f.write(zh_page)

with open('content/pages/en/retrofit-index.md', 'w') as f:
    f.write(en_page)

print("Generated content/pages/zh/retrofit-index.md and en/retrofit-index.md")
