import json

with open('content/catalog/competitors.json', 'r', encoding='utf-8') as fp:
    competitors = json.load(fp)

def get_field(val, lang):
    if isinstance(val, dict):
        return val.get(lang) or val.get('en') or ''
    return str(val)

def build_overview_page(lang):
    is_zh = (lang == 'zh')
    title = "主流后装智能锁竞品工程对比总览 (Competitors)" if is_zh else "Retrofit Smart Lock Competitors Engineering Benchmark"
    desc = "深度对比全球四大标杆后装智能锁（Nuki, Tedee, Danalock, Yale）的机械外形尺寸、安装结构、动力扭矩、供电方案与代际工程取舍。" if is_zh else "In-depth engineering comparison of leading retrofit smart locks: Nuki, Tedee, Danalock, Yale Linus across dimensions, torque, mounting, and powertrain trade-offs."

    rows = []
    for c in competitors:
        cid = c['id']
        brand = c['brand']
        model = c['model']
        gen = c['generation']
        dims = f"{c['dimensionsMm']['height']} &times; {c['dimensionsMm']['width']} &times; {c['dimensionsMm']['depth']} mm"
        mounting = get_field(c['mountingType'], lang)
        locks = get_field(c['compatibleLocks'], lang)
        torque = get_field(c['ratedTorqueNm'], lang)
        power = get_field(c['powerSupply'], lang)
        comm = get_field(c['connectivity'], lang)
        tradeoff = get_field(c['designTradeoffs'], lang)
        src_name = c['sources'][0]['name']
        src_url = c['sources'][0]['url']
        subpage_url = f"/{lang}/competitors-{cid}.html"

        rows.append(f"""
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700;">
          <div style="display: flex; align-items: center; gap: 8px;">
            <img src="{c['brandIcon']}" alt="{brand} icon" width="28" height="28" style="vertical-align: middle;"/>
            <div>
              <a href="{subpage_url}" style="color: #2563eb; text-decoration: underline; font-weight: 700;">{brand} {model}</a>
              <div style="font-size: 0.72rem; color: #64748b; font-weight: 500;">{gen}</div>
            </div>
          </div>
        </td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-family: ui-monospace, monospace; font-size: 0.80rem;">{dims}</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">{mounting}</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">{locks}</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem; font-weight: 600; color: #0f172a;">{torque}</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.82rem;">{power}</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem;">{comm}</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.80rem; color: #475569;">{tradeoff}</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-size: 0.78rem;">
          <a href="{src_url}" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">{src_name} ↗</a>
        </td>
      </tr>""")

    page_content = f"""---
title: "{title}"
description: "{desc}"
slug: "competitors.html"
lang: "{lang}"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/{lang}/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    {'← 返回工程师设计要点 (Design Guide)' if is_zh else '&larr; Back to Design Guide'}
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">COMPETITORS-BENCHMARK &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Hardware Teardown &middot; {'竞品方案横评' if is_zh else 'Competitors Benchmark'}
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">{'主流后装智能锁竞品工程对比总览' if is_zh else 'Retrofit Smart Lock Competitors Engineering Benchmark'}</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    {'研发后装智能锁前，必须先看成熟先驱如何解决空间、动力与锁体兼容性矛盾。本页提炼欧美四大核心品牌在物理公差、固定夹持与动力学上的关键取舍。' if is_zh else 'Before architecting a new retrofit lock, examine how pioneer brands resolved spatial constraints, powertrain torque, and cylinder compatibility. Here are the core trade-offs.'}
  </p>
</div>

<h2 id="comparison-table">{'1. 四大品牌最新旗舰型号横向参数矩阵' if is_zh else '1. Flagship Models Engineering Specification Matrix'}</h2>

<div style="overflow-x: auto; margin-bottom: 32px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #0f172a; color: #ffffff;">
        <th style="padding: 10px 12px; border: 1px solid #334155;">{'产品与品牌' if is_zh else 'Brand &amp; Model'}</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">{'外形尺寸 (高×宽×深)' if is_zh else 'Dimensions (H&times;W&times;D)'}</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">{'安装方式' if is_zh else 'Mounting Interface'}</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">{'适配锁具' if is_zh else 'Target Systems'}</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">{'标称扭矩' if is_zh else 'Rated Torque'}</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">{'供电方案' if is_zh else 'Power Supply'}</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">{'通信协议' if is_zh else 'Connectivity'}</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">{'核心设计取舍' if is_zh else 'Design Trade-offs'}</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">{'数据来源' if is_zh else 'Source Reference'}</th>
      </tr>
    </thead>
    <tbody>
      {''.join(rows)}
    </tbody>
  </table>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  {'相关导航：' if is_zh else 'Related Navigation: '} <a href="/{lang}/design-guide" style="color: #2563eb; text-decoration: underline;">{'工程师设计要点' if is_zh else 'Design Guide'}</a> &middot; <a href="/{lang}/dimension-reference" style="color: #2563eb; text-decoration: underline;">{'物理尺寸速查表' if is_zh else 'Dimension Benchmark'}</a> &middot; <a href="/{lang}/retrofit-index" style="color: #2563eb; text-decoration: underline;">{'改装全景索引树' if is_zh else 'Retrofit Index'}</a>
</div>
"""
    with open(f"content/pages/{lang}/competitors.md", 'w', encoding='utf-8') as fp:
        fp.write(page_content)
    print(f"Generated content/pages/{lang}/competitors.md")

build_overview_page('zh')
build_overview_page('en')
