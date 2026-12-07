---
title: "多点联动锁 (Multipoint Locks) 抬把手与锁点传动机制详情"
description: "深入解析多点联动锁（MPL）在 uPVC 与复合门上的机械传动特征：人手抬把手联动连杆、电机仅锁定锁芯凸轮、防风雨密封阻力与 PZ 中心距待核实测说明。"
slug: "multipoint-locks.html"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回后装设计参考指南 (Design Guide)
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">MPL-KINEMATICS · CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Multipoint Lock Mechanism · 多点锁传动与后装边界
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">多点联动锁 (MPL) 机械机制与后装条件</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    多点联动锁（Multipoint Lock）广泛应用于英国与欧陆的 uPVC 塑料门、断桥铝合金门以及复合门（Composite Door）上。本页面专门阐述其独特的<b>机械联动逻辑</b>、<b>人手上抬把手的前置约束</b>与<b>后装电机的物理可行域</b>。
  </p>
</div>

<h2 id="handle-lift-kinematics">1. 抬把手联动机构工作原理与事实卡</h2>

<div class="fact-card" style="background: #f8fafc; border-left: 4px solid #0284c7; padding: 16px; border-radius: 4px; margin-bottom: 20px;">
  <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
    <span style="font-family: monospace; font-weight: 700; font-size: 0.85rem; color: #0369a1;">fact-mpl-handle-lift-prerequisite</span>
    <span style="background: #e0f2fe; color: #0369a1; font-size: 0.75rem; font-weight: 700; padding: 2px 8px; border-radius: 4px;">Tier A (权威标准/物理约束)</span>
  </div>
  <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 4px;">多点联动锁必须人工抬把手前置约束</div>
  <div style="font-size: 0.85rem; color: #334155; margin-bottom: 8px;">
    <b>约束定义：</b>传统后装电机（如 Nuki、Tedee、Danalock）只能旋转锁芯凸轮，绝对无法提供拉动全门多处钩舌/蘑菇头（需 15~30 N·m 巨大力矩）的驱动力。必须由人手将门把手上抬 45° 驱动连杆到位后，电机方可驱动凸轮将传动齿轮箱死锁。
  </div>
  <div style="font-size: 0.80rem; color: #64748b;">
    <b>可信度与来源：</b>引用来源卡 <a href="/zh/sources/src-en-12209" style="color: #2563eb; text-decoration: underline;">src-en-12209 (EN 12209 机械锁具标准)</a>
  </div>
</div>

<div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.1rem; color: #0f172a;">多点锁传动与动作时序示意图</h3>
  <div style="font-family: monospace; font-size: 0.82rem; background: #0f172a; color: #e2e8f0; padding: 16px; border-radius: 6px; overflow-x: auto; line-height: 1.45;">
+-------------------------------------------------------------+
|                 多点联动锁 (MPL) 机械动作时序               |
+-------------------------------------------------------------+
[门扇合上] ──> [人手用力上抬把手 (~45°)] ──> [顶底锁点全部就位]
                     │ (克服整门胶条密封阻力)
                     ▼
             [后装智能锁电机旋转锁芯]
                     │ (仅需 1.2~1.5 N·m 力矩)
                     ▼
             [凸轮死锁内部连杆机构] ──> [门处于完全布防上锁状态]
  </div>
  <p style="font-size: 0.88rem; color: #475569; margin-top: 12px; line-height: 1.6;">
    <b>重要工程警告：</b>中央锁舌入扣并不代表顶部和底部的多点钩舌已经到位。若使用者未上抬把手便直接触发智能锁关门锁定，锁芯凸轮将直接卡在未到位的连杆死角处，导致电机堵转报警或假锁死。
  </p>
</div>

<h2 id="pz-pending-note">2. 英国多点联动锁 PZ 中心距 (待核实测说明)</h2>

<div class="fact-card" style="background: #fffbeb; border-left: 4px solid #d97706; padding: 16px; border-radius: 4px; margin-bottom: 20px;">
  <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
    <span style="font-family: monospace; font-weight: 700; font-size: 0.85rem; color: #b45309;">fact-pz-multipoint-uk-pending</span>
    <span style="background: #fef3c7; color: #b45309; font-size: 0.75rem; font-weight: 700; padding: 2px 8px; border-radius: 4px;">Tier E (未获取/需实测)</span>
  </div>
  <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 4px;">英国多点联动锁 PZ 中心距分布待核实测</div>
  <div style="font-size: 0.85rem; color: #334155; margin-bottom: 8px;">
    <b>现状说明：</b>虽然行业经验表明英国 uPVC/复合门多点锁常见中心距为 92 mm（如 ERA、Yale、Fullex），但市场上亦存在 68 mm、70 mm 及双方轴（Twin Spindle 92/62 mm）变种。本站严守“无实测不宣称”原则，将英国多点锁准确 PZ 分布与公差标记为待现场工规复核。
  </div>
  <div style="font-size: 0.80rem; color: #64748b;">
    <b>可信度与来源：</b>引用来源卡 <a href="/zh/sources/src-field-measurement" style="color: #2563eb; text-decoration: underline;">src-field-measurement (现场实测待核规范)</a>
  </div>
</div>

<h2 id="unacquired-items">3. 待核与待补充项目清单</h2>
<p style="font-size: 0.90rem; color: #475569; line-height: 1.6;">
  下列关于多点锁的工程细节在权威公开发行文献中暂时缺失，本站严格标注为<b>待核实测</b>，欢迎工程师补充实测样本：
</p>
<ul style="font-size: 0.88rem; color: #334155; line-height: 1.7;">
  <li><b>英国不同品牌多点齿轮箱双轴中心距（Twin Spindle PZ 92/62）实测分布：</b>待核实测。</li>
  <li><b>老旧 PVC 门框下垂导致的上下副扣盒卡死阻力峰值：</b>待核实测。</li>
  <li><b>自动落锁型多点锁（Auto-fire multipoint）触发行程力矩：</b>待核实测。</li>
</ul>

<div style="margin-top: 24px; padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  相关设计分支：<a href="/zh/design-guide#branch-1" style="color: #2563eb; text-decoration: underline;">分支 1: 认锁型与机构分类</a> · <a href="/zh/retrofit-index" style="color: #2563eb; text-decoration: underline;">改装设计全景索引树</a> · <a href="/zh/sources-confidence" style="color: #2563eb; text-decoration: underline;">数据可信度分级体系</a>
</div>
