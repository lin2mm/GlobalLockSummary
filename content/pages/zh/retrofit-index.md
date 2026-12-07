---
title: "后装智能锁改装设计全景索引树 (Retrofit Master Index)"
description: "覆盖智能锁改装设计的 9 大核心主干索引：支持边界、锁型识别、几何量测、扭矩力学、电气动力、门框传感、无线生态与准入合规。"
layout: "default"
lang: "zh"
slug: "retrofit-index.html"
---

<div class="retrofit-tree-wrap" style="max-width: 960px; margin: 0 auto; line-height: 1.6;">
<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 16px 20px; margin-bottom: 24px;">
<h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">🌳 改装设计全景索引导航树 (Retrofit Master Index)</h2>
<p style="margin: 0; font-size: 0.88rem; color: #475569;">从机构定义、物理量测、动力电路到准入合规，涵盖智能锁后装工程的 9 大主干分支。叶子节点均打通对应事实卡 (fact_id) 与来源卡 (source_id)；未上线内容标记为待建。</p>
<div style="margin-top: 10px; font-size: 0.80rem; color: #64748b;">
  <b>数据镜像接口：</b> <a href="/data/retrofit-index.json" style="color: #2563eb; text-decoration: underline;">/data/retrofit-index.json</a> &middot; <a href="/data/facts.json" style="color: #2563eb; text-decoration: underline;">/data/facts.json</a>
</div>
</div>
<section class="retrofit-branch-card" id="node-0" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">0 范围与边界</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">已核实 (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>要点：</b>明确改装可行域，不承诺一把锁适配全部门，逃生门与防火门暂不支持。</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-0-1" style="line-height: 1.5;"><a href="/zh/design-guide#branch-1" style="color: #2563eb; text-decoration: underline; font-weight: 500;">支持与不支持范围</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-0-2" style="line-height: 1.5;"><a href="/zh/design-guide#branch-1" style="color: #2563eb; text-decoration: underline; font-weight: 500;">逃生门与防火门 (暂不支持需单独评估)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-0-3" style="line-height: 1.5;"><a href="/zh/patent-avoidance" style="color: #2563eb; text-decoration: underline; font-weight: 500;">全球锁具多样性与无损约束</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-1" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">1 认锁 (锁型与机构)</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">已核实 (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>要点：</b>先认锁芯与锁体机构，区分欧标、北欧、瑞士、英标及多点联动。</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-1-1" style="line-height: 1.5;"><a href="/zh/euro-locks-overview" style="color: #2563eb; text-decoration: underline; font-weight: 500;">锁芯类型 (欧标/北欧/瑞士/英国椭圆)</a><a href="/zh/sources/src-din-18252" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-cylinder-euro-profile">[cylinder-euro-profile]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-1-2" style="line-height: 1.5;"><a href="/zh/euro-locks-overview" style="color: #2563eb; text-decoration: underline; font-weight: 500;">锁体类型 (单点/多点/自动多点/夜闩/5拨杆)</a><a href="/zh/sources/src-en-12209" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-mpl-handle-lift-prerequisite">[mpl-handle-lift-prerequisite]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
<li id="node-1-3" style="line-height: 1.5;"><a href="/zh/measure" style="color: #2563eb; text-decoration: underline; font-weight: 500;">门与场景 (木门/uPVC/铝框/防火门)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
<li id="node-1-4" style="line-height: 1.5;"><a href="/zh/adapters" style="color: #2563eb; text-decoration: underline; font-weight: 500;">双向应急功能与转接件</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-2" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">2 量 (尺寸与配合)</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">已核实 (Tier B)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>要点：</b>量准 5 个核心尺寸；扣盒深度目前无公开统一定义，需现场实测。</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-2-1" style="line-height: 1.5;"><a href="/zh/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">锁芯 A/B 半长</a><a href="/zh/sources/src-nuki-spec" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-cylinder-exposure-clamp">[cylinder-exposure-clamp]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-2-2" style="line-height: 1.5;"><a href="/zh/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">旋钮直径与外凸高度</a><a href="/zh/sources/src-tedee-2022" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-knob-outer-diameter">[knob-outer-diameter]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
<li id="node-2-3" style="line-height: 1.5;"><a href="/zh/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">背距与中心距 (英国多点PZ待核实测)</a><a href="/zh/sources/src-field-measurement" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-pz-multipoint-uk-pending">[pz-multipoint-uk-pending]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #dc262615; color: #dc2626; border: 1px solid #dc262640; margin-left: 6px;">待核 (Tier E)</span></li>
<li id="node-2-4" style="line-height: 1.5;"><a href="/zh/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">扣盒 (口袋深度未获取实测/锁舌宽)</a><a href="/zh/sources/src-field-measurement" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-strike-pocket-depth-pending">[strike-pocket-depth-pending]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #dc262615; color: #dc2626; border: 1px solid #dc262640; margin-left: 6px;">未获取 (Tier E)</span></li>
<li id="node-2-5" style="line-height: 1.5;"><a href="/zh/design-guide#branch-2" style="color: #2563eb; text-decoration: underline; font-weight: 500;">门缝净间隙</a><a href="/zh/sources/src-din-18251" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-door-gap-clearance">[door-gap-clearance]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
<li id="node-2-6" style="line-height: 1.5;"><a href="/zh/measure" style="color: #2563eb; text-decoration: underline; font-weight: 500;">测量模板与数据提交</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-3" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">3 力与机械</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">已核实 (Tier B)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>要点：</b>标准与厂商扭矩在 1.2–2.0 N·m；老旧门卡阻未获取，需锁匠四步法排查。</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-3-1" style="line-height: 1.5;"><a href="/zh/design-guide#branch-3" style="color: #2563eb; text-decoration: underline; font-weight: 500;">扭矩基准 (EN 12209 摘要 / 厂商标称)</a><a href="/zh/sources/src-en-12209" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-torque-en12209-key-max">[torque-en12209-key-max]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-3-2" style="line-height: 1.5;"><a href="/zh/design-guide#branch-3" style="color: #2563eb; text-decoration: underline; font-weight: 500;">卡阻与错位诊断 (锁匠四步流程)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #47556915; color: #475569; border: 1px solid #47556940; margin-left: 6px;">已核实 (Tier C)</span></li>
<li id="node-3-3" style="line-height: 1.5;"><a href="/zh/tedee-2022-smart-locks-compared" style="color: #2563eb; text-decoration: underline; font-weight: 500;">行程、圈数与动作时间 (360°/720°)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #47556915; color: #475569; border: 1px solid #47556940; margin-left: 6px;">已核实 (Tier C)</span></li>
<li id="node-3-4" style="line-height: 1.5;"><a href="/zh/patent-avoidance#clutch-disconnect" style="color: #2563eb; text-decoration: underline; font-weight: 500;">手动退出与机械应急优先</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-3-5" style="line-height: 1.5;"><a href="/zh/design-guide#branch-1" style="color: #2563eb; text-decoration: underline; font-weight: 500;">多点锁抬把手前置条件</a><a href="/zh/sources/src-en-12209" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-mpl-handle-lift-prerequisite">[mpl-handle-lift-prerequisite]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-4" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">4 驱动与电气 (工程假设)</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #d9770615; color: #d97706; border: 1px solid #d9770640;">工程假设 (Tier D)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>要点：</b>基于 1S 供电、35% 效率估算电流速比；Kelvin 采样与末级绝对磁编码器。</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-4-1" style="line-height: 1.5;"><a href="/zh/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">电机与减速比估算逻辑</a><a href="/zh/sources/src-current-estimate-formula" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-current-calc-single-point-basic">[current-calc-single-point-basic]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">工程假设 (Tier D)</span></li>
<li id="node-4-2" style="line-height: 1.5;"><a href="/zh/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">单节锂电池/干电池供电工况</a><a href="/zh/sources/src-current-estimate-formula" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-current-calc-high-torque-resistant">[current-calc-high-torque-resistant]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">工程假设 (Tier D)</span></li>
<li id="node-4-3" style="line-height: 1.5;"><a href="/zh/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">驱动与硬件锁存过流保护</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
<li id="node-4-4" style="line-height: 1.5;"><a href="/zh/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">Kelvin 电流采样与带载电压监测</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">工程假设 (Tier D)</span></li>
<li id="node-4-5" style="line-height: 1.5;"><a href="/zh/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">末级输出轴绝对磁编码器</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
<li id="node-4-6" style="line-height: 1.5;"><span style="color: #64748b;">功耗预算与续航估算 (待建)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">待建 (Tier D)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-5" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">5 状态感知与门框模块</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #d9770615; color: #d97706; border: 1px solid #d9770640;">工程假设 (Tier D)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>要点：</b>区分关门与上锁，真值表融合感知，离线时只报未验证。</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-5-1" style="line-height: 1.5;"><span style="color: #64748b;">状态真值表 (输出轴/门位/入扣/抬把手) (待建)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">待建 (Tier D)</span></li>
<li id="node-5-2" style="line-height: 1.5;"><span style="color: #64748b;">入扣传感方案 (微动/探针/磁力) (待建)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">待建 (Tier D)</span></li>
<li id="node-5-3" style="line-height: 1.5;"><span style="color: #64748b;">薄膜 FPC 尾巴与扣盒耐久 (待建)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">待建 (Tier D)</span></li>
<li id="node-5-4" style="line-height: 1.5;"><span style="color: #64748b;">门框模块供电与续航 (待建)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">待建 (Tier D)</span></li>
<li id="node-5-5" style="line-height: 1.5;"><a href="/zh/field-issues#fl-04" style="color: #2563eb; text-decoration: underline; font-weight: 500;">离线时报推断锁定或未验证</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-6" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">6 无线与软件生态</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">已核实 (Tier B)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>要点：</b>门锁与门框握手，Matter-over-Thread 前置条件，有界自学习。</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-6-1" style="line-height: 1.5;"><span style="color: #64748b;">门锁与门框模块近场握手 (待建)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">待建 (Tier D)</span></li>
<li id="node-6-2" style="line-height: 1.5;"><a href="/zh/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">BLE, Thread, Matter 准入路径</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
<li id="node-6-3" style="line-height: 1.5;"><span style="color: #64748b;">第三方商业生态生态类型 (待建)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">待建 (Tier D)</span></li>
<li id="node-6-4" style="line-height: 1.5;"><a href="/zh/design-guide#branch-4" style="color: #2563eb; text-decoration: underline; font-weight: 500;">OTA 固件与有界自学习防堵转</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740; margin-left: 6px;">已核实 (Tier B)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-7" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">7 安全与市场合规</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">已核实 (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>要点：</b>RED 网络安全强制，CRA 法案落地，2027 电池可更换法规。</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-7-1" style="line-height: 1.5;"><a href="/zh/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">RED + EN 18031 网络安全强制</a><a href="/zh/sources/src-eu-red-cybersecurity" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-compliance-red-cybersecurity">[compliance-red-cybersecurity]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-7-2" style="line-height: 1.5;"><a href="/zh/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">欧盟 CRA 网络韧性法案 I 类</a><a href="/zh/sources/src-eu-cra-regulation" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-compliance-eu-cra-class1">[compliance-eu-cra-class1]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-7-3" style="line-height: 1.5;"><a href="/zh/design-guide#branch-5" style="color: #2563eb; text-decoration: underline; font-weight: 500;">电池法规与运输 (UN 38.3 / 可更换)</a><a href="/zh/sources/src-eu-battery-regulation" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-compliance-battery-removability">[compliance-battery-removability]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-7-4" style="line-height: 1.5;"><a href="/zh/euro-locks-overview#safety-alert" style="color: #2563eb; text-decoration: underline; font-weight: 500;">EN 12209 / EN 16867 防火逃生</a><a href="/zh/sources/src-en-179-1125" style="margin-left: 6px; font-size: 0.68rem; font-family: monospace; color: #2563eb; text-decoration: underline;" title="fact-compliance-panic-egress-en179">[compliance-panic-egress-en179]</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-7-5" style="line-height: 1.5;"><a href="/zh/sources-confidence" style="color: #2563eb; text-decoration: underline; font-weight: 500;">隐私保护与无泄密铁律</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
</ul>
</div>
</section>
<section class="retrofit-branch-card" id="node-8" style="margin-bottom: 20px; border: 1px solid #e2e8f0; border-radius: 8px; background: #fff; overflow: hidden;">
<div style="background: #f1f5f9; padding: 12px 16px; border-bottom: 1px solid #e2e8f0; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
<h3 style="margin: 0; font-size: 1.05rem; font-weight: 700; color: #0f172a;">8 验证与数据</h3>
<span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #15803d15; color: #15803d; border: 1px solid #15803d40;">已核实 (Tier A)</span>
</div>
<div style="padding: 14px 16px;">
<p style="margin: 0 0 12px; font-size: 0.86rem; color: #334155;"><b>要点：</b>测试清单，可信度分级体系，待核条目与数据提交。</p>
<ul style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #475569; display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 10px;">
<li id="node-8-1" style="line-height: 1.5;"><span style="color: #64748b;">台架与现场测试清单 (待建)</span><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #d9770615; color: #d97706; border: 1px solid #d9770640; margin-left: 6px;">待建 (Tier D)</span></li>
<li id="node-8-2" style="line-height: 1.5;"><a href="/zh/sources-confidence" style="color: #2563eb; text-decoration: underline; font-weight: 500;">数据来源与可信度分级体系</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-8-3" style="line-height: 1.5;"><a href="/zh/sources-confidence#pages-status-summary" style="color: #2563eb; text-decoration: underline; font-weight: 500;">待核条目清单 (现场需复核)</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
<li id="node-8-4" style="line-height: 1.5;"><a href="#feedback" style="color: #2563eb; text-decoration: underline; font-weight: 500;">提交需求与纠错数据</a><span style="font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #15803d15; color: #15803d; border: 1px solid #15803d40; margin-left: 6px;">已核实 (Tier A)</span></li>
</ul>
</div>
</section>
</div>
