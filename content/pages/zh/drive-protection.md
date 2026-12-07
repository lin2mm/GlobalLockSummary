---
title: "电机驱动电路保护原则与台架验证 (Drive Protection)"
description: "探讨后装智能锁电机驱动电路设计与硬件保护原则：TI DRV8213 作为实验台架候选选型（非投板批准）、硬件停机锁存、欠压监测、机械退出优先及防死拧策略（全标 工程假设工程假设）。"
slug: "drive-protection.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回后装设计参考指南 (Design Guide)
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">DRIVE-PROTECTION · CC BY 4.0</span>
</div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">第 5 步 / 共 7 步 (研发闭环流程)</span>
  <a href="/zh/site-map" style="color: #cbd5e1; text-decoration: underline;">查看全站 7 步地图 →</a>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Bench Verification · 可信度 D（工程假设）
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">电机驱动电路保护原则与台架验证</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    后装电机在老旧门或卡阻工况下极易进入过载堵转状态。本页面系统阐述 H 桥驱动的<b>硬件停机锁存</b>、<b>欠压监测</b>与<b>异常不自动重试</b>原则。德州仪器 <b>TI DRV8213</b> 仅作为实验室测试台架的候选评估芯片，<b>明确声明不构成投板生产批准</b>。所有电路阈值均标记为<b>待台架验证</b>。
  </p>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  【本页重点】：落实 Kelvin 四线电流采样与硬件过流快速切断，严格遵守欧标逃生与防火门不可破坏合规准则。
</div>

<h2 id="protection-principles">1. 五大核心驱动保护设计原则</h2>

<div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px; margin-bottom: 24px;">
  <ol style="font-size: 0.88rem; color: #334155; line-height: 1.8; margin-bottom: 0;">
    <li><b>硬件停机锁存（Hardware Latch-off）：</b>过流检测必须由 H 桥芯片内部比较器或专用硬件电路在微秒级时间内切断 MOS 管栅极驱动，应严格避免单纯依赖软件轮询 ADC 判定；一旦触发过流保护，电路必须保持在锁存断开状态，直到主控单片机发出明确的复位命令。</li>
    <li><b>硬件看门狗与超时切断（Hardware Timeout）：</b>在驱动供电路上设立独立硬件定时器，即使 MCU 固件死机或出现指针跑飞，任何单次电机旋转脉冲一旦超过极限时间（如 8 秒），硬件强制切断驱动电源，杜绝线圈持续通电起火。</li>
    <li><b>母线欠压与跌落监测（VM Undervoltage）：</b>锂电池内阻在低温或老化时显著增大，电机大电流启动瞬态可能引发系统母线电压骤降。当 VM 跌落至临界阈值时立即刹车停机，防止单片机发生欠压复位（Brown-out Reset）导致系统失控。</li>
    <li><b>机械人工退出优先（Manual Egress Override）：</b>传动减速齿轮箱必须具备单向单向离合器、电磁脱扣或超越离合机构，当电机堵转停机或断电死锁在锁舌伸出状态时，室内旋钮必须能够被人手以正常力矩强行旋转退出，应严格避免因电机故障将人员反锁在室内。</li>
    <li><b>遇阻报错位，应严格避免盲目自动重试：</b>若锁舌在伸出过程中受阻触发过流或堵转，电机应严格避免执行反复满负荷撞击敲打动作；系统必须立即退回安全间隙、向云端和手机发出“锁舌卡阻/错位报警”，等待人工介入排查。</li>
  </ol>
</div>

<h2 id="bench-candidate">2. 台架候选芯片 TI DRV8213 评估与待验证阈值</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px; margin-bottom: 24px;">
  <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
    <h3 style="margin: 0; font-size: 1.05rem; color: #0f172a;">TI DRV8213 数据手册基准概览</h3>
    <a href="/zh/sources/src-ti-drv8213" style="font-size: 0.80rem; color: #2563eb; text-decoration: underline;">查看来源数据手册 →</a>
  </div>
  <p style="font-size: 0.88rem; color: #334155; line-height: 1.6;">
    德州仪器 DRV8213 是一款集成电流采样镜像与可调过流保护的低压全桥电机驱动芯片。在实验室搭建动态力矩与电流测试台架时，该芯片可用于捕获不同欧洲锁体的堵转特性（引用来源卡：<code>src-ti-drv8213</code>，数据来源：TI 官方数据手册，可信度：A 级）：
  </p>
  <ul style="font-size: 0.86rem; color: #334155; line-height: 1.7; margin-bottom: 0;">
    <li><b>工作电压范围：</b>1.65 V 至 11 V（覆盖 1S 锂电池 3.0V–4.2V 全生命周期工作区间）。</li>
    <li><b>集成电流检测镜像 (IPROPI)：</b>无需外部大功率毫欧采样电阻，引脚直接输出与电机工作电流成比例的微安级模拟镜像，降低板面发热与布线寄生电感。</li>
    <li><b>芯片内部比较器过流停机：</b>通过外部 IREF 偏置电阻设定停机保护门限。</li>
  </ul>
  <div style="background: #fffbeb; border-left: 4px solid #f59e0b; padding: 12px; margin-top: 14px; font-size: 0.82rem; color: #78350f;">
    <b>台架验证工程提示（所有阈值均标定为待台架验证）：</b><br/>
    - 过流停机阈值 I_limit：<b>待台架测试确定</b>（初步工程假设预设为 1.8 A ~ 2.5 A，需根据电机型号具体标定）。<br/>
    - 启动冲击电流消隐时间 t_blank：<b>待台架测试确定</b>（通常需设置 50 µs ~ 200 µs 以避开直流电机换向电刷火花与转子启动尖峰）。<br/>
    - 母线电压掉电告警门限 V_brownout：<b>待台架测试确定</b>（需在 -10°C 低温箱中搭配老化电池实测内阻跌落）。
  </div>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  相关设计分支：<a href="/zh/torque-current-estimate" style="color: #2563eb; text-decoration: underline;">电机扭矩与工作电流理论推导</a> · <a href="/zh/design-guide#branch-4" style="color: #2563eb; text-decoration: underline;">分支 4: 电机驱动与减速比</a> · <a href="/zh/retrofit-index" style="color: #2563eb; text-decoration: underline;">改装设计全景索引树</a>
</div>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/zh/state-sensing" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 上一步</a>
  <a href="/zh/open-items" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">下一步: 6. 做验证与测试 &rarr;</a>
</div>
