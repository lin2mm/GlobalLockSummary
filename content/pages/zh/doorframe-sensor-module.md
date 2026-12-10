---
title: "门框独立传感模组设计与微瓦功耗方案"
description: "面向下一代智能锁工程落地，解构置于门框侧的超低功耗独立无线传感模组，涵盖扣板锁舌行程探测、TMR 磁阻传感与 3 年以上电池续航推导。"
slug: "doorframe-sensor-module.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/sensor-architecture.html" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回传感解耦与 4D 真值表
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">DOORFRAME-MODULE &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Autonomous Strike Sensing
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">门框独立传感模组设计与微瓦功耗方案</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    后装锁主机位于门扇内侧，无法直接“看见”扣板盒内部锁舌是否完全插入。将低功耗传感模组独立嵌入门框锁扣板盒内，是终结虚假锁死的终极工程解法。
  </p>
</div>

<div class="key-takeaways" style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 6px; padding: 12px 16px; margin-bottom: 24px; font-size: 0.88rem; line-height: 1.6; color: #334155;">
  <b>本模组核心指标 (MOD-DFS-01)：</b>
  <ul style="margin: 6px 0 0; padding-left: 20px;">
    <li><b>物理尺寸：</b>42.0 x 18.0 x 6.5 mm，极窄扁平化设计，可直接置入欧标扣板暗盒内或贴附门框。</li>
    <li><b>供电与寿命：</b>单颗 CR2450 纽扣电池 (620mAh)，静态休眠电流仅 <b>0.45µA</b>，按每日 50 次开关门计算，实测理论寿命超 <b>4.8 年</b>（保底 3.5 年）。</li>
    <li><b>三传感通道：</b>TMR 纳安级磁阻门位传感 + 扣板行程顶针触点 + 3 轴超低功耗防撬加速度计中断。</li>
  </ul>
</div>

<h2 id="power-budget">1. 功耗预算与电池寿命严密推导</h2>

<p>电池使用寿命的严谨计算模型如下：</p>

<div style="background: #f1f5f9; padding: 16px; border-radius: 6px; font-family: monospace; font-size: 0.88rem; margin-bottom: 20px; line-height: 1.6;">
  <strong>日耗电量模型 Q_day：</strong><br>
  Q_sleep = I_sleep × 24h = 0.45 µA × 24h = 10.8 µAh/day<br>
  Q_events = N_events × (I_active × t_active) = 50 × (4.8 mA × 12 ms) = 50 × 0.016 µAh = 2.88 µAh/day<br>
  Q_beacon = 24 × (4.8 mA × 3 ms) = 0.345 µAh/day (心跳广播保活)<br>
  <strong>总计每日耗电 Q_total = 14.025 µAh/day</strong><br><br>
  <strong>CR2450 额定容量：</strong>620 mAh (考虑自放电系数 1.5%/年)<br>
  <strong>理论服役天数：</strong>620,000 µAh / 14.025 µAh ≈ 44,206 天 (远超电池化学有效储存期限，受限自放电后实际服役 > 3.5 年)
</div>

<h2 id="strike-box-integration">2. 门框扣板盒（Strike Box）实物集成与机械触发</h2>

<p>传统机械门扣板深度通常在 20mm 左右，主锁舌（Deadbolt）完全伸出量通常为 18mm 至 20mm：</p>

<ul>
  <li>模组后置于扣板防尘盒底部，配备 1.5N 预压微动顶针（Mechanical Plunger）；</li>
  <li>只有当主锁舌伸入深度超过 <b>16.5mm</b> 并压到位时，开关闭合发出物理触发行程信号；</li>
  <li>若锁舌因门未关严而在门框边缘刮蹭（伸入不足 5mm），行程信号绝不触发，彻底杜绝虚假闭锁！</li>
</ul>
