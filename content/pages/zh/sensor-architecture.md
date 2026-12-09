---
title: "锁舌与门位传感解耦架构与 4D 真值表"
description: "深度解析智能锁‘虚假锁死’隐患根源，建立门位传感器 (DPS) 与锁舌行程传感器 (BPS) 硬件解耦架构与 6 维物理状态真值表。"
slug: "sensor-architecture.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/competitors-brands.html" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回后装锁与工程体系
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">SENSOR-ARCHITECTURE &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Hardware Decoupled Sensing
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">锁舌与门位传感解耦架构与 4D 真值表</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    在后装智能锁领域，“电机走完全程 = 门已安全锁好”是最致命的技术误区。本章解构门位传感与锁舌行程感知，阐明为什么必须在硬件层彻底解耦，并建立全场景物理状态真值矩阵。
  </p>
</div>

<div class="key-takeaways" style="background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 6px; padding: 12px 16px; margin-bottom: 24px; font-size: 0.88rem; line-height: 1.6; color: #334155;">
  <b>本页重点：</b>
  <ol style="margin: 6px 0 0; padding-left: 20px;">
    <li><b>虚假闭锁痛点 (Air-Lock Hazard)：</b>单靠电机旋转编码器无法识别门是否合拢，虚开时伸出锁舌将导致随后的撞门事故或空门大开而虚报平安。</li>
    <li><b>双传感解耦架构：</b>门位传感器 (DPS, Door Position Sensor) 判定门框几何相对位置；锁舌行程传感器 (BPS, Bolt Position Sensor) 判定锁舌入扣深度。</li>
    <li><b>Matter 1.3 / 1.4 标准对齐：</b>分别映射 <code>DoorLock</code> Cluster 下的 <code>LockState</code> 与 <code>DoorState</code>，绝不合并为一个伪布尔量。</li>
  </ol>
</div>

<h2 id="danger-of-coupling">1. 传统单传感耦合方案的致命缺陷</h2>

<p>许多初级后装锁仅依靠锁体内部霍尔传感器或步进电机反电动势/堵转电流来判定状态：</p>

<ul>
  <li><b>场景 A（空气中空伸锁舌）：</b>用户出门时以为门已碰上，随手在 App 点下闭锁或触发自动定时上锁。此时门缝被地毯或鞋子挡住留有 5cm 缝隙。电机顺利旋转 720°，App 弹窗提示“已锁好”并向 HomeKit / Google Home 广播 <code>Locked</code>。实际上房门虚掩，入室盗窃风险极高。</li>
  <li><b>场景 B（锁舌伸出撞框）：</b>锁舌在门大开时被伸出，刮风或家人随手用力带门，伸出的硬化钢锁舌以极高动能撞击门框包边木线条或金属扣板，导致齿轮箱崩齿或门框崩裂。</li>
</ul>

<h2 id="truth-table">2. 门与锁舌解耦 4D 物理真值表</h2>

<p>通过独立物理感知通道，系统可在微控制器 (MCU) 逻辑中实现严谨的状态机判断：</p>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.88rem; background: #fff;">
    <thead>
      <tr style="background: var(--th-bg, #0f172a); color: var(--th-fg, #ffffff);">
        <th style="padding: 10px; border: 1px solid #334155; text-align: left;">状态标识</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: center;">门位 (DPS)</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: center;">主锁舌 (BPS)</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: left;">物理事实与安全定义</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: center;">Matter 映射</th>
        <th style="padding: 10px; border: 1px solid #334155; text-align: center;">电机与报警行为</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom: 1px solid #e2e8f0;">
        <td style="padding: 10px; font-weight: 700; color: #16a34a;">STATE_SECURE_LOCKED</td>
        <td style="padding: 10px; text-align: center; background: #f0fdf4;">CLOSED (关紧)</td>
        <td style="padding: 10px; text-align: center; background: #f0fdf4;">EXTENDED (伸出)</td>
        <td style="padding: 10px;">门已关紧，主锁舌完全伸入扣板。最安全常态。</td>
        <td style="padding: 10px; text-align: center; font-family: monospace;">Closed / Locked</td>
        <td style="padding: 10px; color: #16a34a;">正常允许解锁指令</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0;">
        <td style="padding: 10px; font-weight: 700; color: #2563eb;">STATE_UNLOCKED_READY</td>
        <td style="padding: 10px; text-align: center; background: #eff6ff;">CLOSED (关紧)</td>
        <td style="padding: 10px; text-align: center; background: #eff6ff;">RETRACTED (收回)</td>
        <td style="padding: 10px;">门在门框内靠斜舌闭合，主锁舌收回。按压把手即可推门。</td>
        <td style="padding: 10px; text-align: center; font-family: monospace;">Closed / Unlocked</td>
        <td style="padding: 10px; color: #2563eb;">允许执行上锁或拉斜舌</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0; background: #fef2f2;">
        <td style="padding: 10px; font-weight: 700; color: #dc2626;">STATE_AIR_LOCK_PROTRUSION</td>
        <td style="padding: 10px; text-align: center; color: #dc2626; font-weight: 700;">OPEN (未合)</td>
        <td style="padding: 10px; text-align: center; color: #dc2626; font-weight: 700;">EXTENDED (伸出)</td>
        <td style="padding: 10px; color: #991b1b; font-weight: 600;">
          <strong>高危虚假闭锁</strong>：门未关好但锁舌悬空伸出。随时存在撞击门框风险。
        </td>
        <td style="padding: 10px; text-align: center; font-family: monospace; color: #dc2626;">Open / Fault</td>
        <td style="padding: 10px; color: #dc2626; font-weight: 700;">立即主动缩回锁舌并蜂鸣警告</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0;">
        <td style="padding: 10px; font-weight: 700; color: #d97706;">STATE_AJAR_UNLOCKED</td>
        <td style="padding: 10px; text-align: center;">OPEN (大开/虚开)</td>
        <td style="padding: 10px; text-align: center;">RETRACTED (收回)</td>
        <td style="padding: 10px;">正常出入通行中，或离开后忘记关门。</td>
        <td style="padding: 10px; text-align: center; font-family: monospace;">Open / Unlocked</td>
        <td style="padding: 10px;">禁止自动伸出主锁舌；超时蜂鸣</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0; background: #fff7ed;">
        <td style="padding: 10px; font-weight: 700; color: #ea580c;">STATE_MECHANICAL_JAM</td>
        <td style="padding: 10px; text-align: center;">CLOSED (关紧)</td>
        <td style="padding: 10px; text-align: center; color: #ea580c; font-weight: 700;">MID_TRAVEL (中途卡阻)</td>
        <td style="padding: 10px;">门已关紧，但密封胶条阻力过大或对不准导致电机堵转中断。</td>
        <td style="padding: 10px; text-align: center; font-family: monospace; color: #ea580c;">Closed / Jam</td>
        <td style="padding: 10px; color: #ea580c;">执行反转退避释放机械应力后告警</td>
      </tr>
      <tr style="border-bottom: 1px solid #e2e8f0; background: #fee2e2;">
        <td style="padding: 10px; font-weight: 700; color: #7f1d1d;">STATE_TAMPER_EXTERNAL_FORCE</td>
        <td style="padding: 10px; text-align: center; color: #7f1d1d; font-weight: 700;">FORCED_OPEN (位移突变)</td>
        <td style="padding: 10px; text-align: center; font-weight: 700;">EXTENDED (锁舌伸出)</td>
        <td style="padding: 10px; color: #7f1d1d; font-weight: 700;">
          <strong>暴力撬门/破门报警</strong>：主锁舌锁死但门位传感器骤变为开门，扣板已被破坏。
        </td>
        <td style="padding: 10px; text-align: center; font-family: monospace; color: #7f1d1d;">Open / Tamper</td>
        <td style="padding: 10px; color: #7f1d1d; font-weight: 700;">触发最高级本地防盗警报与云端推送</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="industrial-implementation">3. 标杆后装锁传感技术路径比对</h2>

<p>欧美代表性后装锁在处理解耦传感时的取舍各有不同：</p>

<ul>
  <li><b>Nuki (Smart Lock 3.0 / 4.0 / Ultra)：</b>
    <ul>
      <li>早期采用外贴磁铁门接触传感器 (Door Sensor)；</li>
      <li>Ultra 与 4.0 Pro 优化了无磁传感器（光学红外测距飞行时间与加速度计融合），判定门扇开合角度；</li>
      <li>若门未合拢，固件拦截任何自动闭锁动作（Auto Lock Inhibit）。</li>
    </ul>
  </li>
  <li><b>August Wi-Fi (DoorSense)：</b>
    <ul>
      <li>业界最早标配外置 DoorSense 磁传感器的厂商之一，支持暗装（门框打孔埋入）或明装；</li>
      <li>结合 DoorSense 数据流，支持“随手关门即刻上锁”以及“未合拢防伸出机制”。</li>
    </ul>
  </li>
  <li><b>Yale Linus L2 (内置/外置 Doorscan)：</b>
    <ul>
      <li>标配磁吸门磁传感配件，将门缝微距状态输入闭环算法，杜绝锁舌悬空空转。</li>
    </ul>
  </li>
</ul>
