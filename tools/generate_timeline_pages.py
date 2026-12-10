import json

with open('content/catalog/timeline.json', 'r', encoding='utf-8') as fp:
    brands_data = json.load(fp)

def build_timeline_page(lang):
    is_zh = (lang == 'zh')
    title = "主流后装智能锁品牌产品代际演进时间线 (Timeline)" if is_zh else "Retrofit Smart Lock Brand Product Evolution Timeline"
    desc = "梳理全球四大标杆品牌（Nuki, Tedee, Yale, Danalock）从初代至今的完整产品迭代时间线：上市年份、后装类型、动力扭矩与关键架构演化。" if is_zh else "Comprehensive product iteration timeline for leading retrofit smart lock brands: Nuki, Tedee, Yale, and Danalock across hardware generations."

    blocks = []

    for b in brands_data:
        brand = b['brand']
        icon = b['brandIcon']
        gens = b['generations']

        gen_cards = []
        for g in gens:
            g_name = g['name']
            g_rel = g['release']
            g_src = g['releaseSource']
            g_mount = g['mountingType'][lang]
            g_dims = g['dimensionsMm']
            g_torque = g['torque']
            g_cond = g['torqueCondition'][lang]
            g_power = g['power']
            g_comm = g['connectivity']
            g_change = g['keyChanges'][lang]

            gen_cards.append(f"""
      <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px; margin-bottom: 14px; box-shadow: 0 1px 3px rgba(0,0,0,0.04);">
        <div style="display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 8px; flex-wrap: wrap;">
          <h4 style="margin: 0; font-size: 1.02rem; font-weight: 700; color: #0f172a;">{g_name}</h4>
          <span style="font-size: 0.78rem; font-weight: 700; background: #0284c715; color: #0284c7; padding: 2px 8px; border-radius: 4px; border: 1px solid #0284c740;">
            {'上市年份：' if is_zh else 'Launch: '}{g_rel}
          </span>
        </div>
        <div style="font-size: 0.78rem; color: #64748b; margin-bottom: 8px;">
          <b>{'年份出处：' if is_zh else 'Source: '}</b>{g_src}
        </div>
        <ul style="font-size: 0.84rem; color: #334155; line-height: 1.7; margin: 0 0 8px; padding-left: 18px;">
          <li><b>{'后装类型：' if is_zh else 'Retrofit Type: '}</b><span style="color: #0f172a; font-weight: 600;">{g_mount}</span></li>
          <li><b>{'外形尺寸：' if is_zh else 'Dimensions: '}</b>{g_dims} <span style="font-size: 0.75rem; color: #64748b;">({g['dimensionSource']})</span></li>
          <li><b>{'标称扭矩：' if is_zh else 'Torque: '}</b>{g_torque} ({g_cond})</li>
          <li><b>{'供电方案：' if is_zh else 'Power: '}</b>{g_power} &middot; <b>{'通信协议：' if is_zh else 'Radio: '}</b>{g_comm}</li>
        </ul>
        <div style="background: #f8fafc; border-left: 3px solid #0284c7; padding: 8px 12px; font-size: 0.82rem; color: #0f172a;">
          <b>{'关键变化：' if is_zh else 'Key Evolution: '}</b>{g_change}
        </div>
      </div>""")

        blocks.append(f"""
  <div style="margin-bottom: 36px;">
    <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 14px; border-bottom: 2px solid #0f172a; padding-bottom: 8px;">
      <img src="{icon}" alt="{brand} icon" width="32" height="32"/>
      <h3 style="margin: 0; font-size: 1.25rem; font-weight: 800; color: #0f172a;">{brand} {'系列产品演进' if is_zh else 'Product Evolution'}</h3>
    </div>
    {''.join(gen_cards)}
  </div>""")

    page = f"""---
title: "{title}"
description: "{desc}"
slug: "competitors-timeline.html"
lang: "{lang}"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/{lang}/competitors" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    {'← 返回竞品对比总览' if is_zh else '&larr; Back to Competitors Overview'}
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">TIMELINE &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Product Generations &middot; {'硬件代际图谱' if is_zh else 'Hardware Timeline'}
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">{'主流后装智能锁品牌产品代际演进时间线' if is_zh else 'Retrofit Smart Lock Brand Product Evolution Timeline'}</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    {'逐代梳理 Nuki, Tedee, Yale, Danalock 的上市时间、后装安装类型（保留锁芯 vs 更换模组芯）、尺寸测量口径与关键设计演化。' if is_zh else 'Tracing release dates, retrofit installation types (retaining cylinder vs swapping modular core), dimensional measuring standards, and key design trade-offs across generations.'}
  </p>
</div>

<div style="max-width: 900px; margin: 0 auto;">
  {''.join(blocks)}
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569; margin-top: 24px;">
  {'相关导航：' if is_zh else 'Related Navigation: '} <a href="/{lang}/competitors" style="color: #2563eb; text-decoration: underline;">{'竞品横评参数矩阵' if is_zh else 'Competitors Matrix'}</a> &middot; <a href="/{lang}/design-guide" style="color: #2563eb; text-decoration: underline;">{'工程师设计要点' if is_zh else 'Design Guide'}</a> &middot; <a href="/{lang}/sources-confidence" style="color: #2563eb; text-decoration: underline;">{'数据来源与可信度' if is_zh else 'Sources & Confidence'}</a>
</div>
"""
    with open(f"content/pages/{lang}/competitors-timeline.md", 'w', encoding='utf-8') as fp:
        fp.write(page)
    print(f"Generated content/pages/{lang}/competitors-timeline.md")

build_timeline_page('zh')
build_timeline_page('en')
