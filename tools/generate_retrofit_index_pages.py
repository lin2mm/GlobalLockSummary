import json

with open('content/catalog/retrofit-index.json') as f:
    tree = json.load(f)

with open('content/catalog/facts.json') as f:
    facts = json.load(f)

fact_map = {f['fact_id']: f for f in facts}

def build_branch_html(branch, lang):
    is_zh = (lang == 'zh')
    b_name = branch['name'][lang]
    b_summary = branch['summary'][lang]
    b_tier = branch.get('tier', 'A')
    b_status = branch.get('status', {}).get(lang, 'Verified' if not is_zh else '已核实')
    b_id = branch['id']

    tier_colors = {
        'A': ('#15803d15', '#15803d', '#15803d40'),
        'B': ('#0284c715', '#0284c7', '#0284c740'),
        'C': ('#47556915', '#475569', '#47556940'),
        'D': ('#d9770615', '#d97706', '#d9770640'),
        'E': ('#dc262615', '#dc2626', '#dc262640')
    }
    bg, fg, border = tier_colors.get(b_tier, ('#47556915', '#475569', '#47556940'))

    items_html = []
    for c in branch.get('children', []):
        c_name = c['name'][lang]
        c_tier = c.get('tier', 'A')
        c_link = c.get('link' if is_zh else 'linkEn') or c.get('link')
        c_status = c.get('status', {}).get(lang, 'Verified' if not is_zh else '已核实')
        c_id = c['id']
        fact_ref = c.get('fact_id')

        c_bg, c_fg, c_border = tier_colors.get(c_tier, ('#47556915', '#475569', '#47556940'))

        fact_badge = ""
        if fact_ref and fact_ref in fact_map:
            fact_badge = f'<a href="/{lang}/sources/{fact_map[fact_ref]["source_id"]}" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="{fact_ref}">[{fact_ref.replace("fact-", "")}]</a>'

        link_tag = ""
        if c_link:
            link_tag = f'<a href="{c_link}" style="color: #2563eb; text-decoration: underline; font-weight: 500;">{c_name}</a>'
        else:
            link_tag = f'<span style="color: #64748b;">{c_name}</span>'

        status_tag = f'<span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: {c_bg}; color: {c_fg}; border: 1px solid {c_border}; margin-left: 6px;">{c_status} (Tier {c_tier})</span>'

        items_html.append(f'<li id="{c_id}" style="line-height: 1.5;">{link_tag}{fact_badge}{status_tag}</li>')

    items_str = '\n'.join(items_html)

    return f"""<section class="retrofit-branch-card" id="{b_id}" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">{b_name}</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: {bg}; color: {fg}; border: 1px solid {border};">{b_status} (Tier {b_tier})</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>{'要点：' if is_zh else 'Key Scope: '}</b>{b_summary}</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
{items_str}
</ul>
</div>
</section>"""

# 1. Update retrofit-index.json with fact_ids
# Let's map facts to appropriate leaf nodes:
fact_node_mapping = {
    'node-1-1': 'fact-cylinder-euro-profile',
    'node-1-2': 'fact-mpl-handle-lift-prerequisite',
    'node-2-1': 'fact-cylinder-exposure-clamp',
    'node-2-2': 'fact-knob-outer-diameter',
    'node-2-3': 'fact-pz-multipoint-uk-pending',
    'node-2-4': 'fact-strike-pocket-depth-pending',
    'node-2-5': 'fact-door-gap-clearance',
    'node-3-1': 'fact-torque-en12209-key-max',
    'node-3-5': 'fact-mpl-handle-lift-prerequisite',
    'node-4-1': 'fact-current-calc-single-point-basic',
    'node-4-2': 'fact-current-calc-high-torque-resistant',
    'node-7-1': 'fact-compliance-red-cybersecurity',
    'node-7-2': 'fact-compliance-eu-cra-class1',
    'node-7-3': 'fact-compliance-battery-removability',
    'node-7-4': 'fact-compliance-panic-egress-en179',
}

for b in tree:
    for c in b.get('children', []):
        cid = c['id']
        if cid in fact_node_mapping:
            c['fact_id'] = fact_node_mapping[cid]

with open('content/catalog/retrofit-index.json', 'w') as f:
    json.dump(tree, f, indent=2, ensure_ascii=False)
print("Updated content/catalog/retrofit-index.json with fact_ids")

for lang in ['zh', 'en']:
    is_zh = (lang == 'zh')
    header_title = "后装智能锁改装设计全景索引树 (Retrofit Master Index)" if is_zh else "Retrofit Master Index Tree (9 Engineering Branches)"
    header_desc = "覆盖智能锁改装设计的 9 大核心主干索引：支持边界、锁型识别、几何量测、扭矩力学、电气动力、门框传感、无线生态与准入合规。" if is_zh else "Comprehensive 9-branch engineering taxonomy for retrofit smart locks: scope boundaries, lock identification, kinematics, torque dynamics, electrical drive, sensing, protocols, and market compliance."

    intro_box = f"""<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px 20px; margin-bottom: 24px;">
<h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">🌳 {'改装设计全景索引导航树 (Retrofit Master Index)' if is_zh else 'Retrofit Master Index Architecture Tree'}</h2>
<p style="margin: 0; font-size: 0.88rem; color: #475569;">{'从机构定义、物理量测、动力电路到准入合规，涵盖智能锁后装工程的 9 大主干分支。叶子节点均打通对应事实卡 (fact_id) 与来源卡 (source_id)；未上线内容标记为待建。' if is_zh else 'From kinematic definition, physical measurement, powertrain dynamics to EU regulatory compliance. Leaf nodes link directly to granular fact cards (fact_id) and authoritative literature source cards (source_id).'}</p>
<div style="margin-top: 10px; font-size: 0.80rem; color: #64748b;">
  <b>{'数据镜像接口：' if is_zh else 'Machine-Readable JSON Mirror: '}</b> <a href="/data/retrofit-index.json" style="color: #2563eb; text-decoration: underline;">/data/retrofit-index.json</a> &middot; <a href="/data/facts.json" style="color: #2563eb; text-decoration: underline;">/data/facts.json</a>
</div>
</div>"""

    branches_rendered = '\n'.join([build_branch_html(b, lang) for b in tree])

    page_content = f"""---
title: "{header_title}"
description: "{header_desc}"
layout: "default"
lang: "{lang}"
slug: "retrofit-index.html"
---

<div class="retrofit-tree-wrap" style="max-width: 960px; margin: 0 auto; line-height: 1.6;">
{intro_box}
{branches_rendered}
</div>
"""
    with open(f'content/pages/{lang}/retrofit-index.md', 'w') as f:
        f.write(page_content)
    print(f"Generated content/pages/{lang}/retrofit-index.md")

