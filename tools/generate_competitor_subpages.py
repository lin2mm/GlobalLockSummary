import json

with open('content/catalog/competitors.json', 'r', encoding='utf-8') as fp:
    competitors = json.load(fp)

def get_field(val, lang):
    if isinstance(val, dict):
        return val.get(lang) or val.get('en') or ''
    return str(val)

for c in competitors:
    cid = c['id']
    brand = c['brand']
    model = c['model']

    for lang in ['zh', 'en']:
        is_zh = (lang == 'zh')
        title = f"{brand} {model} 架构拆解与后装工程分析" if is_zh else f"{brand} {model} Teardown & Retrofit Engineering Analysis"
        desc = f"深度拆解 {brand} {model} 的物理外形尺寸、安装方式透视、动力总成扭矩测试条件与版本迭代历史。" if is_zh else f"Engineering teardown of {brand} {model}: physical dimensions, mounting mechanics, powertrain torque conditions, and version iteration log."

        hist_items = []
        for v in c['versionHistory']:
            hist_items.append(f"<li><b>{v['year']} ({v['model']}):</b> {v['change'][lang]}</li>")

        content = f"""---
title: "{title}"
description: "{desc}"
slug: "competitors-{cid}.html"
lang: "{lang}"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/{lang}/competitors" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    {'← 返回竞品对比总览' if is_zh else '&larr; Back to Competitors Overview'}
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">TEARDOWN &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 12px;">
    <img src="{c['brandIcon']}" alt="{brand} icon" width="36" height="36"/>
    <span style="font-size: 0.82rem; font-weight: 700; color: #38bdf8; text-transform: uppercase;">
      {brand} &middot; {c['generation']}
    </span>
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">{brand} {model}</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    {'设计思路：' if is_zh else 'Core Design Philosophy: '}<b>{get_field(c['designTradeoffs'], lang)}</b>
  </p>
</div>

<h2 id="key-specs">{'1. 关键工程指标' if is_zh else '1. Critical Specifications'}</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <ul style="font-size: 0.88rem; color: #334155; line-height: 1.8; margin: 0; padding-left: 20px;">
    <li><b>{'物理外形尺寸：' if is_zh else 'Dimensions: '}</b>{c['dimensionsMm']['height']} &times; {c['dimensionsMm']['width']} &times; {c['dimensionsMm']['depth']} mm</li>
    <li><b>{'安装接口方式：' if is_zh else 'Mounting Interface: '}</b>{get_field(c['mountingType'], lang)}</li>
    <li><b>{'适配锁具范围：' if is_zh else 'Compatible Locks: '}</b>{get_field(c['compatibleLocks'], lang)}</li>
    <li><b>{'标称输出扭矩：' if is_zh else 'Rated Torque: '}</b>{get_field(c['ratedTorqueNm'], lang)} ({get_field(c['torqueCondition'], lang)})</li>
    <li><b>{'电源与续航：' if is_zh else 'Power Supply: '}</b>{get_field(c['powerSupply'], lang)}</li>
    <li><b>{'通信总线协议：' if is_zh else 'Connectivity: '}</b>{get_field(c['connectivity'], lang)}</li>
  </ul>
</div>

<h2 id="version-iterations">{'2. 版本迭代历史' if is_zh else '2. Version Iteration History'}</h2>

<div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <ol style="font-size: 0.88rem; color: #334155; line-height: 1.8; margin: 0; padding-left: 20px;">
    {''.join(hist_items)}
  </ol>
</div>

<h2 id="engineering-takeaways">{'3. 对后装智能锁研发的启示 (工程倾向)' if is_zh else '3. Architectural Insights &amp; Engineering Tendencies'}</h2>

<div style="background: #f1f5f9; border-left: 4px solid #2563eb; border-radius: 0 8px 8px 0; padding: 16px 20px; margin-bottom: 24px;">
  <ul style="font-size: 0.88rem; color: #1e293b; line-height: 1.7; margin: 0; padding-left: 20px;">
    <li><b>{'传动轴向深度的权衡：' if is_zh else 'Axial Clearance: '}</b>{'机身凸出若大于 60mm，极易在推拉门或反向平开门打到门框，必须优先控制厚度。' if is_zh else 'Axial projection above 60mm risks rebate collision; thickness reduction takes precedence.'}</li>
    <li><b>{'防脱落与扭矩反作用力支点：' if is_zh else 'Reaction Torque Counter-Lever: '}</b>{'输出扭矩达 1.5 N·m 以上时，单纯依靠双面背胶极易撕裂，必须具备金属底板或螺栓机械卡位。' if is_zh else 'High torques (>1.5 N·m) shear double-sided tape; rigid baseplates or screw clamping are essential.'}</li>
    <li><b>{'机械应急钥匙通路保留：' if is_zh else 'Emergency Keyway Override: '}</b>{'设计倾向于优先兼容带有双向应急离合器 (Danger Function) 的欧标锁芯，防止电机卡滞导致锁死室外。' if is_zh else 'Engineering tendency prioritizes double-clutch cylinders to eliminate lockout risks upon power failure.'}</li>
  </ul>
</div>

<div style="padding: 12px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  {'官方技术出处：' if is_zh else 'Official Source: '} <a href="{c['sources'][0]['url']}" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">{c['sources'][0]['name']} ↗</a>
</div>
"""
        with open(f"content/pages/{lang}/competitors-{cid}.md", 'w', encoding='utf-8') as fp:
            fp.write(content)
        print(f"Generated content/pages/{lang}/competitors-{cid}.md")

