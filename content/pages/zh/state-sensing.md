---
title: "后装智能锁状态检测技术参考 | GlobalLockSummary"
description: "整理公开官方资料中智能锁及其门状态配件对门状态、锁状态、校准状态和异常状态的感知与反馈方式,涵盖 August、Tedee、SwitchBot、Nuki,并标明未公开的技术信息。"
slug: "state-sensing.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回后装设计参考指南 (Design Guide)
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">SENSING-ENGINEERING · CC BY 4.0</span>
</div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">第 4 步 / 共 7 步 (研发闭环流程)</span>
  <a href="/zh/site-map" style="color: #cbd5e1; text-decoration: underline;">查看全站 7 步地图 →</a>
</div>

# 后装智能锁状态检测技术参考
门状态、锁体位置与传感器检测原理及工程适配
## 智能锁及门状态配件

本页整理公开官方资料中，智能锁及其门状态配件对**门状态、锁状态、校准状态和异常状态**的感知与反馈方式。重点是区分“门是否开/关”与“锁是否上锁/解锁”：两者相关，但不是同一个状态。

> **资料边界：** 本页只陈述官方资料明确公开的产品功能、安装关系、校准步骤和故障提示。官方没有披露的内部传感器型号、电路、算法或判定阈值，一律标为“未公开”，不根据产品表现反推内部结构。

<a id="top-four-state-truth-table"></a>

## 1. 状态真值表：四维状态与“可否报告已锁”判定

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  仅凭电机旋钮转动到设定角度，绝不能得出“门已锁好”的结论。严谨的状态感知必须融合<b>输出轴绝对位置</b>、<b>门位（开/关）</b>、<b>锁舌是否真正伸入扣盒（入扣）</b>以及<b>多点锁抬把手就绪状态</b>四个维度：
</p>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">组合编号</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">输出轴位置</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">门位状态</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">锁舌入扣</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">抬把手就绪 (MPL)</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">物理实际状态</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">可否报告已锁</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S1</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">已打到位</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">关门</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">完全入扣</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">是（或单点锁不适用）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">完全上锁</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 700;">✅ 可报告已锁</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S2</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">已打到位</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">开门</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">未入扣</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">门开着锁舌空打</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">❌ 严禁报告已锁 (报警)</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S3</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">已打到位</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">关门</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">未入扣</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">锁舌顶在门框外（虚锁）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">❌ 严禁报告已锁 (极危险)</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S4</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">已打到位</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">关门</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">中央入扣</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">否 (未抬把手)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">多点锁未布防 (副锁点悬空)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 700;">⚠️ 仅报“把手未抬” (禁报已锁)</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S5</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">未到位/堵转</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">关门</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">部分入扣</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">是</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">锁舌卡阻阻滞中途</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">❌ 卡阻报警并停机锁存</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S6</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">任意</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">离线/未知</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">离线/未知</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #64748b; font-weight: 600;">门框传感器离线</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #64748b; font-weight: 700;">⚠️ 仅报告“推断锁定”或“未验证”</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background: #fff1f2; border: 1.5px solid #f43f5e; border-radius: 6px; padding: 14px 18px; margin-bottom: 24px;">
  <b style="color: #9f1239;">多点联动锁特别警示：</b>
  在多点锁门上，<b>单个中央扣盒内的传感器无法证明全门上下钩舌全部已锁好</b>。若未上抬把手，上下副锁舌并未伸入扣盒，此时单凭中央锁芯转到位就报告“已安全上锁”属于致命误报，极易导致风雨渗透或被直接外力撬开。
</div>

<a id="top-detected-facts"></a>

## 核心原则:检测到的事实不会自动推出下一层结论

| 检测到的事实 | 不能自动证明 |
| --- | --- |
| 电机停止 | 锁舌已到位 |
| 旋钮转到校准位置 | 锁舌实际位置 |
| 锁舌到位 | 门扇已经关闭 |
| 门扇关闭 | 锁已锁定 |
| 门位传感器显示关闭 | 锁舌已经伸出 |

<a id="sensor-comparison"></a>

## 01｜品牌与产品横向对比

| 品牌 / 产品 | 门状态检测 | 锁体校准 | 核心技术区别 |
|---|---|---|---|
| August Smart Lock + DoorSense | 配套 DoorSense 门磁组件；与锁联合校准，并通过实际开关门验证 | Door State Calibration；读数异常时可重新校准 | 磁场影响读数的说明仅见于 Connected by August / Yale Access 排障资料；内部检测原理未公开，不检测锁舌伸出量。详见[August 技术案例](#august-smart-lock-doorsense)。 |
| Tedee Door Sensor + GO / PRO | 独立 Door Sensor；在 App 中标定门关闭与微开位置，兼容 PRO、GO、GO2 | 锁体旋转范围校准，包括拉簧校准；与门状态校准独立 | 门状态校准记录门开闭位置，锁体校准记录上锁/解锁旋转范围；内部编码器与传感器方案未公开。详见[Tedee 技术案例](#tedee-door-sensor-go-pro-锁体校准)。 |
| SwitchBot Lock | 磁性感应区位于电池安装区域；检测门打开与关闭 | 首次安装及更换电池后校准上锁/解锁位置；支持重新校准 | 磁体安装距离、朝向及状态不一致排查条件均有明确限制；不得套用到 Lock Pro。内部角度检测方案未公开。详见[SwitchBot 技术案例](#switchbot-lock-lock-pro)。 |
| SwitchBot Lock Pro | 磁性感应区位于旋钮下方左侧；支持 App 门状态查看 | 手动校准上锁/解锁位置，包含门虚掩约 **10 cm**（配套磁体）时的测试 | 磁体可安装在旋钮主体任一侧，水平距离 **20–40 mm**（配套磁体）；官方安装页要求确认磁体朝向（磁体的可检测部位为侧面），并可能需按门框调整，具体见官方图示。不得套用 Lock 的安装与故障排查条件。详见[SwitchBot 技术案例](#switchbot-lock-lock-pro)。 |
| Nuki Smart Lock + Door Sensor | 外置 Door Sensor（传感器+磁体）；通过不同门状态下的磁场强度变化识别门状态 | Door Sensor 校准要求在步骤间缓慢移动门；Motor blocked 排障资料未定义锁体位置校准 | 外置 Door Sensor 适用于 Smart Lock 3.0 及更新型号；与 **Smart Lock 2.0 内置传感器（beta）**区分。Motor blocked 是锁体异常提示，相关排障资料未限定型号；内部检测原理未公开。详见[Nuki 技术案例](#nuki-smart-lock-nuki-door-sensor)。 |

## 02｜状态检测技术概览

本页整理公开官方资料中，后装智能锁及其门状态配件对三类状态的检测与反馈方式。三类状态相互独立，不能互相替代。

| 检测对象 | 包含内容 | 对应章节 |
|---|---|---|
| A. 门状态 | Open / Closed / Ajar，门扇相对门框的位置 | 03、04、05 |
| B. 锁体位置 | Locked / Unlocked，锁体旋转范围、校准与位置记录 | 03、05 |
| C. 运行与异常状态 | Motor blocked、卡滞排查、App 状态与现场状态不一致 | 03、05 |

门状态、锁体位置与电机异常状态是三个不同的问题：门已关闭不代表锁已上锁，锁显示已上锁不代表门已关闭，校准完成不代表锁舌到位。官方没有披露的内部传感器型号、算法与阈值一律标为“未公开”，不根据产品表现反推。

<a id="03-检测方式分类矩阵"></a>

## 03｜检测方式分类

| 技术类别 | 涉及品牌和型号 | 官方明确披露的检测依据 | 已知功能 | 不能推断的内容 |
|---|---|---|---|---|
| **A. 磁体与传感器配对式门状态检测** | August Smart Lock + DoorSense<br>Tedee Door Sensor (PRO/GO/GO2)<br>SwitchBot Lock<br>SwitchBot Lock Pro<br>Nuki Door Sensor (Smart Lock 3.0+) | - August: Connected by August / Yale Access 说明提到磁场与读数关系<br>- Tedee: 传感器与磁体配对，测量两者间距离判断<br>- SwitchBot: 磁体配合锁体感应区检测开/关<br>- Nuki: 在门关闭、虚掩和打开状态下测量磁场强度 | - 识别门扇相对门框的物理位置（Open / Closed / Ajar）<br>- 支持 App 状态查看与门状态校准<br>- 验证门扇是否处于闭合或微开状态 | 不能认定各品牌内部器件、采样方式或算法相同；不能把某品牌披露的“磁场”或“磁场强度”自动套用到其他品牌；内部传感器型号未公开；不能推断锁舌是否完全伸出到位 |
| **B. 锁体旋转位置校准与位置记录** | Tedee GO / PRO<br>SwitchBot Lock<br>SwitchBot Lock Pro | - Tedee: 校准用于确定完成上锁和解锁所需的旋转范围（含拉簧校准）<br>- SwitchBot: 校准用于学习并记录上锁和解锁位置（Lock Pro 含 **10 cm**（配套磁体）虚掩测试） | - 记录锁体电机旋转行程极限与基准位置<br>- 提供智能锁界面的锁定/解锁状态参考<br>- 支持按键或指令执行旋转动作 | 官方“记录位置”或“学习旋转范围”不足以证明内部使用编码器、磁性角度传感器、霍尔器件或其他特定硬件；不代表系统能独立确认门锁锁舌已完全到位伸出 |
| **C. 异常状态与故障排查** | Nuki Smart Lock (未区分型号)<br>SwitchBot Lock | - Nuki: 锁体无法按要求转动时提示 “motor blocked”，官方列举门体阻力、障碍物或电量原因<br>- SwitchBot: 提供 Lock 卡滞排查指引（同轴度、电量）及 App 状态与实际不一致指引（App **8.4+**、固件 **6.8+**（器件未公开）） | - 用户排查指引与异常状态提示<br>- 指引用户检查手动顺畅度、更换电池或改用钥匙重新校准 | 异常提示属于排查指引，不应直接当作独立传感器类别；SwitchBot 排查说明未证明设备会主动上报 Jammed 或状态不同步；官方未披露原理时不得推断为“电流检测”“扭矩检测”或“编码器堵转判断” |

<a id="02-安装位置与结构参数矩阵"></a>

## 04｜安装位置与结构参数

| 产品 / 组件 | 传感器位置 | 磁体位置 | 安装距离 | 方向与校准要求 | 官方资料链接 |
|---|---|---|---|---|---|
| August DoorSense | 安装在门框附近，与 August Smart Lock 配合 | 配套专用磁体 | 按型号区分（单位 inch，官方页面原值）：Wi-Fi Smart Lock 表面安装距门框边缘 **1–1.5 inch**（配套专用磁体），距伸出锁舌下沿 **1.5 inch**（配套专用磁体）内，嵌入安装距锁舌挡板边缘不超过 **1–1.5 inch**（配套专用磁体）；Smart Lock Pro 与第三代表面安装距门框边缘 **1.5 inch**（配套专用磁体）内，距伸出锁舌上沿 **1.5 inch**（配套专用磁体）内，嵌入安装距锁舌挡板下沿不超过 **1.5 inch**（配套专用磁体）；Connected by August / Yale Access 表面安装距门框边缘 **1.5 inch**（配套专用磁体）内并与锁模块对齐，嵌入安装距锁舌挡板上沿 **1.5–3.5 inch**（配套专用磁体）并与模块对齐。读数不准确时官方建议将外壳向锁体方向移近后重新校准。 | 官方建议在 App 中联合校准并通过实际开关门验证；Connected by August / Yale Access 排障说明提醒磁场环境变化影响读数 | [How to Install: DoorSense™](https://support.august.com/what-is-doorsensetm-Hk4vL1A_z) |
| Tedee Door Sensor | 安装在门框或门扇相对位置（兼容 PRO、GO、GO2） | 与传感器相对安装在门扇或门框 | 关门状态下磁体与传感器的推荐间隙为 **3–20 mm**（配套专用磁体）（官方 Door Sensor 安装手册）；其他位置与朝向要求见官方手册。 | 通过 App 校准门关闭位置及门微开位置，校准后实际开关门确认图示变化；内部检测方式未公开 | [Tedee Door Sensor](https://tedee.com/knowledge-base/tedee-door-sensor/) |
| Tedee GO / PRO | 智能锁安装于门内侧锁芯/旋钮 | 不适用（锁体驱动单元） | 不适用 | 锁体旋转范围校准（上锁、解锁、拉簧校准），用于确定所需旋转范围；与 Door Sensor 校准独立 | [Tedee GO/PRO: calibration](https://tedee.com/knowledge-base/tedee-go-pro-calibration/) |
| SwitchBot Lock | 锁体电池安装区域内部集成磁性感应区 | 安装在门框上配合感应区 | 水平距离不超过 **30 mm**（配套磁体）；垂直距离不超过 **95 mm**（配套磁体，安装座完全拉出时计算） | 磁体应以白色标记面或其反面朝向锁的安装区域；首次安装及换电池后需重新校准以记录上锁与解锁位置 | [SwitchBot Lock：门开关状态检测](https://support.switch-bot.com/hc/en-us/articles/4416708439191-Check-the-Status-of-a-Door-Opening-and-Closing-with-SwitchBot-Lock) · [SwitchBot Lock：校准与重新校准](https://support.switch-bot.com/hc/en-us/articles/4416608744215-Calibrate-and-Recalibrate-SwitchBot-Lock) |
| SwitchBot Lock Pro | 旋钮下方左侧集成磁性感应区 | 可安装在旋钮主体任一侧 | 水平距离应为 **20–40 mm**（配套磁体）；垂直距离未公开 | 官方安装页要求确认磁体朝向（磁体的可检测部位为侧面），并可能需按门框调整，具体见官方图示；手动校准需记录上锁/解锁位置，包含门虚掩约 **10 cm**（配套磁体）时的开锁测试及关门上锁测试 | [SwitchBot Lock Pro：磁体安装](https://support.switch-bot.com/hc/en-us/articles/19627524497687-How-to-Install-the-Magnet-of-SwitchBot-Lock-Pro) · [SwitchBot Lock Pro：校准与重新校准](https://support.switch-bot.com/hc/en-us/articles/20338729091223-How-to-Calibrate-or-Recalibrate-SwitchBot-Lock-Pro) · [SwitchBot Lock Pro：门状态查看](https://support.switch-bot.com/hc/en-us/articles/21148815315863-How-to-Check-the-Status-of-a-Door-Opening-and-Closing-with-SwitchBot-Lock-Pro) |
| Nuki Door Sensor | 安装在门框上（适用于 Smart Lock 3.0 及更新型号） | 安装在门扇内侧 | 两者间距 **0.5–3 cm**（配套专用磁体） | 传感器上距离 LED 最远的那条边应与磁体下边缘齐平；门在校准步骤间缓慢移动，测量不同状态下的磁场强度；温度/位置变化需重校准 | [Installation & setup of the Door Sensor](https://help.nuki.io/hc/en-001/articles/4402761161489-Installation-setup-of-the-Door-Sensor) · [Troubleshooting guide for the Door Sensor](https://help.nuki.io/hc/en-001/articles/4408430799761-Troubleshooting-guide-for-the-Door-Sensor) |
| Nuki Smart Lock (motor blocked) | 智能锁安装于门内侧锁体旋钮 | 不适用（锁体故障排查） | 不适用 | 提示 “motor blocked” 时检查手动顺畅度与电量；无阻力时重新校准，有阻力先排除机械阻力 | [Resolve the Smart Lock’s “motor blocked” error](https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error) |

*注：安装尺寸只对应原文所述具体型号，不可跨型号套用。没有明确数据的字段如实标注为“未公开”。*

<a id="truth-table"></a>

## 05｜门状态、锁状态与异常状态的区别

本页所引用的官方资料涉及以下不同状态维度与信息类别：

| 状态维度 | 表示什么 | 不能直接证明什么 |
|---|---|---|
| **门状态：Open / Closed / Ajar** | 门扇相对门框的开闭位置，或门状态传感器识别出的状态 | 锁舌是否已伸出到位，门锁是否已进入机械锁定状态 |
| **锁状态：Locked / Unlocked** | 智能锁系统报告的旋转行程或锁定/解锁状态参考 | 门扇一定已关闭，或门体已达到安防物理锁死要求 |
| **旋转位置 / 校准状态** | 锁体在校准流程中已学习并记录的旋转行程极限与基准位置 | 锁舌真实机械伸出位置已被独立验证 |
| **异常提示：Motor blocked 等** | 官方资料中描述的锁体无法按要求转动等异常提示或排查情形 | 内部一定采用电流检测、扭矩采样或某种特定堵转传感器 |
| **App 状态与现场不一致** | 用户界面状态与现场门锁实际情况不一致（SwitchBot 对 Lock 提供排查指引） | 设备一定会主动发出独立的“状态同步异常”告警 |

**核心工程结论：**
- **门关不等于锁上：** 门已关闭，不代表锁已上锁。
- **显示已上锁不等于门已关：** 锁显示已上锁，不应在没有独立门状态证据时推断门已关闭。
- **校准完成不等于锁舌到位：** 校准完成只代表完成了产品定义的校准流程，不自动构成锁舌到位的独立证明。
- **故障排查不能替代现场机械检查：** 官方故障排查说明不能替代对门体、锁体和安装状态的现场检查。

<a id="05-品牌官方技术案例与证据"></a>

## 06｜品牌官方技术案例与证据

每个品牌一个独立工程分析模块，详细陈述官方公开细节：

### August Smart Lock + DoorSense

| 维度 | 官方规范与工程事实 |
|---|---|
| **产品及型号** | August Smart Lock + DoorSense |
| **官方明确披露的功能** | DoorSense 门状态检测、校准和读数验证；App 中与 Smart Lock 一起校准，建议通过实际开关门验证门状态；读数不准确时可重新进行 Door State Calibration；Connected by August / Yale Access 一节排障说明提到磁场变化可能影响读数 |
| **官方安装与校准要求** | DoorSense 安装在门框附近，与 August Smart Lock 配合；官方建议将 DoorSense 外壳向锁体方向移近后重新校准；锁周围磁场发生变化可能影响读数（例如拆下并重新安装锁的前面板，或在锁附近放置其他磁铁） |
| **可确认的工程事实** | 官方资料描述了 DoorSense 与锁联合校准、实际开关门验证，以及读数不准确时的重新校准处理；Connected by August / Yale Access 一节的排障说明提到磁场与读数的关系 |
| **不能据此推断的内容** | 所有 DoorSense 型号或所有软件版本的内部检测方式完全相同；内部传感器型号、具体算法未公开；不检测锁舌是否完全伸出 |
| **官方原始资料链接** | [How to Install: DoorSense™](https://support.august.com/what-is-doorsensetm-Hk4vL1A_z) |

### Tedee Door Sensor + GO / PRO 锁体校准

| 维度 | 官方规范与工程事实 |
|---|---|
| **产品及型号** | Tedee Door Sensor（兼容 PRO、GO、GO2）+ Tedee GO / PRO |
| **官方明确披露的功能** | Door Sensor 是独立门状态传感器组件，通过 App 校准门关闭位置及门微开位置，校准后需实际开关门确认 App 状态图示相应变化；公开说明涉及测量传感器与磁体之间的距离；Tedee GO / PRO 锁体校准用于让锁了解完成上锁和解锁所需的旋转范围，支持拉簧校准 |
| **官方安装与校准要求** | 传感器与磁体分别安装在门框和门扇上；锁体安装于门内侧驱动；门状态校准与锁体旋转校准是两项相互独立的流程，二者目标完全不同，不能混为一谈 |
| **可确认的工程事实** | Door Sensor 兼容 PRO、GO、GO2，独立感知门状态；GO / PRO 锁体有独立的旋转范围校准 |
| **不能据此推断的内容** | 锁体内部采用何种角度传感器或编码器；门传感器的具体内部检测算法与电路未公开 |
| **官方原始资料链接** | [Tedee Door Sensor](https://tedee.com/knowledge-base/tedee-door-sensor/) · [Tedee GO/PRO: calibration](https://tedee.com/knowledge-base/tedee-go-pro-calibration/) |

### SwitchBot Lock / Lock Pro

| 维度 | 官方规范与工程事实 |
|---|---|
| **产品及型号** | SwitchBot Lock 及 SwitchBot Lock Pro（两型号独立区分） |
| **官方明确披露的功能** | - Lock: 磁体检测门打开和关闭；首次安装需校准以记录上锁和解锁位置；可在设置中重新校准；提供卡滞排查指引及状态不一致排查指引（条件：App 8.4+、固件 6.8+；钥匙操作不同步改用钥匙重校准）<br>- Lock Pro: 提供门状态查看图示；首次安装需手动校准以记录上锁和解锁位置，包含门虚掩约 10 cm 时的开锁测试及关门上锁测试 |
| **官方安装与校准要求** | - Lock: 磁体与锁体水平距离不超过 30 mm，垂直距离不超过 95 mm（按高度调节安装座完全拉出时计算）；磁体白色标记面或其反面朝向锁的安装区域；磁性感应区位于电池安装区域；更换电池后需重新校准；同轴度不佳或电量不足影响旋转力<br>- Lock Pro: 磁性感应区位于旋钮下方左侧；磁体安装在旋钮主体任一侧，水平距离 20–40 mm；官方安装页要求确认磁体朝向（磁体的可检测部位为侧面），并可能需按门框调整，具体见官方图示 |
| **可确认的工程事实** | 两个型号均有官方磁体安装及门状态说明；两者的磁性感应区域和安装距离要求不同；两者均有锁定/解锁位置校准流程；Lock 的专属故障说明与排查条件不自动扩展到 Lock Pro |
| **不能据此推断的内容** | 磁性感应器件具体型号未公开；内部角度检测方案未公开；校准不代表锁舌已完全物理到位；排查指引不代表设备主动上报 Jammed |
| **官方原始资料链接** | [SwitchBot Lock：门开关状态检测](https://support.switch-bot.com/hc/en-us/articles/4416708439191-Check-the-Status-of-a-Door-Opening-and-Closing-with-SwitchBot-Lock)<br>[SwitchBot Lock：校准与重新校准](https://support.switch-bot.com/hc/en-us/articles/4416608744215-Calibrate-and-Recalibrate-SwitchBot-Lock)<br>[SwitchBot Lock Pro：磁体安装](https://support.switch-bot.com/hc/en-us/articles/19627524497687-How-to-Install-the-Magnet-of-SwitchBot-Lock-Pro)<br>[SwitchBot Lock Pro：门状态查看](https://support.switch-bot.com/hc/en-us/articles/21148815315863-How-to-Check-the-Status-of-a-Door-Opening-and-Closing-with-SwitchBot-Lock-Pro)<br>[SwitchBot Lock Pro：校准与重新校准](https://support.switch-bot.com/hc/en-us/articles/20338729091223-How-to-Calibrate-or-Recalibrate-SwitchBot-Lock-Pro)<br>[SwitchBot Lock：状态与实际情况不一致时的处理](https://support.switch-bot.com/hc/en-us/articles/4417215711511-What-to-Do-If-the-Status-of-SwitchBot-Lock-on-the-App-Does-Not-Match-In-Real-Life-Situation)<br>[SwitchBot Lock：卡滞排查](https://support.switch-bot.com/hc/en-us/articles/7911260542999-What-to-Do-If-My-SwitchBot-Lock-Gets-Jammed) |

### Nuki Smart Lock + Nuki Door Sensor

| 维度 | 官方规范与工程事实 |
|---|---|
| **产品及型号** | Nuki Smart Lock + Nuki Door Sensor（外置配件） |
| **官方明确披露的功能** | Door Sensor 安装与排障资料适用于 Smart Lock 3.0 及更新型号；Door Sensor 在门关闭、虚掩和打开等不同状态下测量磁场强度以学习并识别门状态；门在校准步骤间缓慢移动；温度或位置变化可能需重新校准；Smart Lock 无法转动时出现 “motor blocked” 异常提示（该排障页未区分型号，列举原因包括门体阻力、障碍物及电量） |
| **官方安装与校准要求** | 传感器安装在门框，磁体安装在门扇内侧；传感器与磁体间距 0.5–3 cm；传感器上距离 LED 最远的那条边应与磁体下边缘齐平；重新校准建议对应手动上锁无需用力的情形，有阻力应先排除阻力；Smart Lock 2.0 内置门传感器（beta）说明与 Smart Lock 3.0+ 外置 Door Sensor 严格区分 |
| **可确认的工程事实** | Smart Lock 3.0 及更新型号的 Door Sensor 通过磁场强度变化识别门状态；“motor blocked” 是故障说明页描述的锁体异常提示，未区分型号；手动上锁无阻力时官方建议重新校准 |
| **不能据此推断的内容** | 锁体内部堵转检测的具体硬件、算法或阈值未公开；单凭提示不能推断采用电流检测或某种特定传感器；motor blocked 与 Door Sensor 是两项机制 |
| **官方原始资料链接** | [Installation & setup of the Door Sensor](https://help.nuki.io/hc/en-001/articles/4402761161489-Installation-setup-of-the-Door-Sensor) · [Troubleshooting guide for the Door Sensor](https://help.nuki.io/hc/en-001/articles/4408430799761-Troubleshooting-guide-for-the-Door-Sensor) · [Resolve the Smart Lock’s “motor blocked” error](https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error) |

<a id="06-待验证问题与未公开信息"></a>

## 07｜待验证问题与未公开信息

以下问题不在缺少证据时作推断：

1. 各品牌锁体内部是否采用编码器、霍尔传感器、磁性角度传感器或其他位置检测器件（未公开）。
2. 各品牌如何将电机运行、旋转位置或机械阻力转换为 Jammed / Motor blocked 等异常提示（未公开）。
3. 各品牌是否检测锁舌实际伸出长度，以及是否存在独立于旋转位置的锁舌到位反馈（未公开）。
4. 不同门厚、门框结构、锁芯类型、多点锁机构和门体变形对检测准确性的量化影响（待验证）。
5. 各品牌传感器的采样频率、阈值、滤波、误差范围和失效安全策略（未公开）。

**当前工程结论：** 官方资料足以确认若干智能锁产品通过磁体与传感器配对关系识别门状态，并通过锁体校准建立上锁与解锁的位置参考；不同品牌对检测依据的公开描述并不相同。现有公开资料不足以还原各品牌锁体内部的完整传感器架构或算法。

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569; margin: 20px 0;">
  相关设计分支：<a href="/zh/design-guide#branch-3" style="color: #2563eb; text-decoration: underline;">分支 3: 动力基准与力矩指标</a> · <a href="/zh/retrofit-index" style="color: #2563eb; text-decoration: underline;">改装设计全景索引树</a> · <a href="/zh/sources-confidence" style="color: #2563eb; text-decoration: underline;">数据可信度分级体系</a>
</div>

<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/zh/torque-current-estimate" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 上一步</a>
  <a href="/zh/drive-protection" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">下一步: 5. 保安全与合规 &rarr;</a>
</div>
