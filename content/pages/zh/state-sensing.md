---
title: "门锁状态感知与入扣传感方案工程分析 (State Sensing)"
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

# 全球智能锁状态感知技术参考
## 智能锁及门状态配件

本页整理公开官方资料中，智能锁及其门状态配件对**门状态、锁状态、校准状态和异常状态**的感知与反馈方式。重点是区分“门是否开/关”与“锁是否上锁/解锁”：两者相关，但不是同一个状态。

> **资料边界：** 本页只陈述官方资料明确公开的产品功能、安装关系、校准步骤和故障提示。官方没有披露的内部传感器型号、电路、算法或判定阈值，一律标为“未公开”，不根据产品表现反推内部结构。

## 01｜品牌与产品案例

### August Smart Lock + DoorSense

August 的 DoorSense 资料涉及门状态检测、校准和读数验证。其官方帮助资料中，Connected by August / Yale Access 一节的排障说明提到使用磁场帮助判断门状态，并指出磁场变化可能影响读数。

DoorSense 可与 Smart Lock 在 App 中一起校准；官方建议通过实际开关门验证门状态。如果读数不准确，可重新进行 Door State Calibration。官方还建议将 DoorSense 外壳向锁体方向移近后重新校准。

Connected by August / Yale Access 一节还提醒：锁周围磁场发生变化可能影响 DoorSense 读数，例如拆下并重新安装锁的前面板，或在锁附近放置其他磁铁。

- **可确认：** 官方资料描述了 DoorSense 与锁联合校准、实际开关门验证，以及读数不准确时的重新校准处理；Connected by August / Yale Access 一节的排障说明提到磁场与读数的关系。
- **不能据此推断：** 所有 DoorSense 型号或所有软件版本的内部检测方式完全相同；也不能据此确定内部传感器型号、具体算法或锁舌是否完全伸出。
- **官方资料：** [How to Install: DoorSense™](https://support.august.com/what-is-doorsensetm-Hk4vL1A_z)

### Tedee Door Sensor（兼容 PRO、GO、GO2）+ GO / PRO 锁体校准

Tedee Door Sensor 是独立的门状态传感器组件。官方安装资料展示了传感器与磁体分别安装在门框和门扇上的方式，并通过 App 校准门关闭位置及门微开位置；校准后需要实际开关门，确认 App 中的门状态图示会相应变化。Tedee 的公开说明涉及测量传感器与磁体之间的距离，官方未披露其内部检测方式。

Tedee GO / PRO 的锁体校准是另一项独立流程：官方说明校准用于让锁了解完成上锁和解锁所需的旋转范围；步骤包括上锁、解锁，以及在启用相关功能时进行拉簧校准。锁体校准不能与 Door Sensor 的门状态校准混为一谈。

- **可确认：** Door Sensor 兼容 PRO、GO、GO2；独立感知门状态；GO / PRO 锁体有旋转范围校准；两类校准目标不同。
- **不能据此推断：** 锁体内部采用何种角度传感器或编码器；门传感器的具体内部检测算法。
- **官方资料：** [Tedee Door Sensor](https://tedee.com/knowledge-base/tedee-door-sensor/) · [Tedee GO/PRO: calibration](https://tedee.com/knowledge-base/tedee-go-pro-calibration/)

### SwitchBot Lock / Lock Pro

SwitchBot 官方资料需要按型号区分。

**SwitchBot Lock：**
- 官方说明 Lock 可通过磁体检测门打开和关闭。
- 官方给出的安装参考为：磁体与锁体的水平距离不超过 30 mm，垂直距离不超过 95 mm。垂直距离按锁的高度调节安装座完全拉出时的状态计算。
- 门开关状态检测页说明，磁体应以白色标记面或其反面朝向锁的安装区域；磁性感应区域位于电池安装区域。
- 官方校准说明指出，首次安装需要校准，以记录上锁和解锁位置；可在设置中重新校准。
- 官方资料将更换电池后重新校准、同轴度不佳导致旋转阻力或卡滞、电量不足影响旋转力等问题，明确归于 SwitchBot Lock。不能将这些限定条件自动套用到 Lock Pro。
- SwitchBot 另有针对 Lock 的 App 状态与实际门锁状态不一致的排查说明，适用条件包括 App 版本 8.4 或更高版本、固件版本 6.8 或更高版本。处理方式包括更新 App 和固件、重新校准；如果使用钥匙操作后状态不同步，指引要求改用钥匙重新校准。该说明仅适用于 SwitchBot Lock。

**SwitchBot Lock Pro：**
- 官方说明 Lock Pro 的磁性感应区域位于旋钮下方左侧；磁体可安装在旋钮主体任一侧，水平距离应为 20–40 mm。该磁体安装页未提及磁体方向。
- Lock Pro 首次安装需手动校准，以记录上锁和解锁位置。官方校准流程还包含门虚掩约 10 cm 时的开锁测试，以及关门后的上锁测试。
- 官方 App 帮助页说明可查看门状态图示。
- 不把 SwitchBot Lock 的磁体安装朝向、水平/垂直距离、状态不同步排查条件或特定故障说明自动扩展到 Lock Pro，除非对应 Lock Pro 官方资料另有明确说明。

- **可确认：** 两个型号均有官方磁体安装及门状态相关说明；两者的磁性感应区域和安装距离要求不同；两者均有锁定/解锁位置校准流程。
- **不能据此推断：** 磁性感应器件的具体型号、内部角度检测方案、校准即代表锁舌已完全到位。
- **官方资料：**
- [SwitchBot Lock：门开关状态检测](https://support.switch-bot.com/hc/en-us/articles/4416708439191-Check-the-Status-of-a-Door-Opening-and-Closing-with-SwitchBot-Lock)
- [SwitchBot Lock：校准与重新校准](https://support.switch-bot.com/hc/en-us/articles/4416608744215-Calibrate-and-Recalibrate-SwitchBot-Lock)
- [SwitchBot Lock Pro：磁体安装](https://support.switch-bot.com/hc/en-us/articles/19627524497687-How-to-Install-the-Magnet-of-SwitchBot-Lock-Pro)
- [SwitchBot Lock Pro：门状态查看](https://support.switch-bot.com/hc/en-us/articles/21148815315863-How-to-Check-the-Status-of-a-Door-Opening-and-Closing-with-SwitchBot-Lock-Pro)
- [SwitchBot Lock Pro：校准与重新校准](https://support.switch-bot.com/hc/en-us/articles/20338729091223-How-to-Calibrate-or-Recalibrate-SwitchBot-Lock-Pro)
- [SwitchBot Lock：状态与实际情况不一致时的处理](https://support.switch-bot.com/hc/en-us/articles/4417215711511-What-to-Do-If-the-Status-of-SwitchBot-Lock-on-the-App-Does-Not-Match-In-Real-Life-Situation)
- [SwitchBot Lock：卡滞排查](https://support.switch-bot.com/hc/en-us/articles/7911260542999-What-to-Do-If-My-SwitchBot-Lock-Gets-Jammed)

### Nuki Smart Lock + Nuki Door Sensor

Nuki Door Sensor 由传感器和磁体组成。Nuki Door Sensor 的安装和排障资料适用于 Smart Lock 3.0 及更新型号；官方安装说明建议将传感器安装在门框、磁体安装在门扇内侧。官方给出的传感器与磁体间距为 0.5–3 cm；传感器上**距离 LED 最远的那条边**应与磁体下边缘齐平。

Nuki 官方校准说明明确指出：Door Sensor 会在门关闭、虚掩和打开等不同状态下测量磁场强度，以学习并识别这些门状态。门应在校准各步骤间缓慢移动。官方也说明，温度变化或传感器/磁体位置变化可能需要重新校准。

Nuki 的 “motor blocked” 是锁体无法按要求转动时出现的异常提示。该故障说明页面没有区分具体 Smart Lock 型号。官方列举的可能原因包括门体阻力或障碍物，并建议检查门是否能手动顺畅上锁、检查电量。官方的重新校准建议对应手动上锁无需用力的情形；如果手动上锁存在阻力，应先排除阻力问题。该提示属于锁体异常反馈，不等于门磁检测方式，也不能单凭该提示推断内部采用电流检测或某一种特定传感器。

Smart Lock 2.0 另有内置门传感器（beta）相关说明，不应与适用于 Smart Lock 3.0 及更新型号的外置 Nuki Door Sensor 配件混为一谈。

- **可确认：** Smart Lock 3.0 及更新型号的 Door Sensor 通过磁场强度变化识别门状态；“motor blocked”是 Nuki 故障说明页面描述的锁体异常提示，该页面未区分型号；在手动上锁无需用力时，官方建议重新校准。
- **不能据此推断：** 锁体内部堵转检测的具体硬件、算法或阈值。
- **官方资料：** [Installation & setup of the Door Sensor](https://help.nuki.io/hc/en-001/articles/4402761161489-Installation-setup-of-the-Door-Sensor) · [Troubleshooting guide for the Door Sensor](https://help.nuki.io/hc/en-001/articles/4408430799761-Troubleshooting-guide-for-the-Door-Sensor) · [Resolve the Smart Lock’s “motor blocked” error](https://help.nuki.io/hc/en-001/articles/33845417966097-Resolve-the-Smart-Lock-s-motor-blocked-error)

## 02｜检测方式分类

### A. 磁体与传感器配对式门状态检测

部分产品在门框与门扇相对位置安装磁体与传感器，通过门打开、关闭或虚掩时两者之间的相对关系变化，识别门状态。不同品牌公开描述的检测依据并不完全相同：

- August DoorSense：Connected by August / Yale Access 一节的排障说明提到磁场与门状态判断及读数变化的关系。
- Nuki Door Sensor：官方明确说明在关闭、虚掩、打开状态下测量磁场强度；该 Door Sensor 资料适用于 Smart Lock 3.0 及更新型号。
- SwitchBot Lock / Lock Pro：官方说明磁体安装位置与门状态检测功能；两个型号的感应区域和安装距离分别处理。
- Tedee Door Sensor：官方说明传感器与磁体配对安装，并通过门状态校准；其公开说明涉及传感器与磁体之间的距离判断。

**边界：** 不同品牌的产品结构、磁体布局、传感器位置和校准流程并不相同。不能因为都使用磁体，就认定其内部器件、采样方式或算法相同。尤其不能把某一品牌明确披露的“磁场强度”或“磁场”表述自动套用到其他品牌。

### B. 锁体旋转位置校准 / 位置记录

部分智能锁在安装或重新校准时，让设备学习上锁与解锁位置或所需旋转范围。

本页有官方资料支持的案例：
- Tedee GO / PRO：官方称校准用于确定完成上锁和解锁所需的旋转范围。
- SwitchBot Lock / Lock Pro：官方称校准用于记录上锁和解锁位置。

**边界：** “记录位置”或“学习旋转范围”是官方公开的功能描述，不足以证明内部使用编码器、磁性角度传感器、霍尔器件或其他特定硬件；也不等于系统能独立确认门锁锁舌已完全到位。

### C. 异常状态与故障排查

不同品牌的官方资料中包含异常提示或故障排查情形，例如 Nuki 的 “motor blocked”，以及 SwitchBot Lock 的卡滞排查和 App 状态与实际情况不一致问题。

这些资料说明用户可能遇到相应的异常或状态不一致情形，但不能一概表述为设备都会主动上报 “Jammed” 或“状态不同步”。SwitchBot 的相关页面属于用户排查指引，并未据此证明设备会主动上报 Jammed 或状态不同步提示。

**边界：** 异常提示是产品反馈或排查资料中的信息，不应直接当作一种独立传感器类别。若官方没有披露内部检测原理，不应写成“电流检测”“扭矩检测”或“编码器堵转判断”。

## 03｜安装位置与结构

| 产品 / 组件 | 官方公开的安装关系或位置 | 官方公开的关键要求 |
|---|---|---|
| August DoorSense | DoorSense 安装在门框附近，与 August Smart Lock 配合 | Connected by August / Yale Access 一节的排障说明提到磁场与读数的关系；官方建议校准并验证开关门状态；读数不准确时可将外壳向锁体方向移近后重新校准 |
| Nuki Door Sensor | 传感器在门框，磁体在门扇内侧；适用于 Smart Lock 3.0 及更新型号 | 两者间距 0.5–3 cm；传感器上距离 LED 最远的边与磁体下边缘齐平；按 App 流程校准 |
| Tedee Door Sensor | 传感器与磁体分别安装在门框/门扇相对位置 | 通过门关闭和微开位置进行校准，并按官方步骤验证门状态变化；兼容 PRO、GO、GO2 |
| SwitchBot Lock | 磁体配合锁体磁性感应区域；感应区域位于电池安装区域 | 水平距离不超过 30 mm；垂直距离不超过 95 mm，按高度调节安装座完全拉出时计算；白色标记面或其反面朝向锁的安装区域 |
| SwitchBot Lock Pro | 磁体安装在旋钮主体任一侧 | 感应区域在旋钮下方左侧；水平距离 20–40 mm；该磁体安装页未提及磁体方向 |

安装尺寸是各品牌、各型号的官方条件，不可跨型号套用。实际安装还应以对应产品最新官方安装说明及门体结构为准。

<h2 id="truth-table">04｜检测逻辑与状态区分</h2>

本页所引用的官方资料涉及以下不同状态或信息类别：

| 状态维度 | 表示什么 | 不能据此直接认定什么 |
|---|---|---|
| 门状态：Open / Closed / Ajar | 门扇相对门框的位置，或门状态传感器识别出的状态 | 锁舌是否已伸出 |
| 锁状态：Locked / Unlocked | 智能锁报告的锁定/解锁状态 | 门扇一定已关闭，或门已达到安防要求 |
| 旋转位置 / 校准状态 | 锁体已学习的旋转范围或位置参考 | 锁舌真实机械位置已被独立验证 |
| 异常提示：Motor blocked 等 | 官方资料中描述的锁体异常提示或故障排查情形 | 内部一定采用电流、扭矩或某种特定传感器 |
| App 状态与现场不一致 | 用户看到的 App 状态与实际门锁情况不一致；SwitchBot 对 Lock 提供了相应排查说明 | 设备一定会主动发出独立的“状态同步异常”告警 |

**重要区分：**
- 门已关闭，不代表锁已上锁。
- 锁显示已上锁，不应在没有独立门状态证据时推断门已关闭。
- 校准完成只代表完成了产品定义的校准流程，不自动构成锁舌到位的独立证明。
- 官方故障排查说明不能替代对门体、锁体和安装状态的现场检查。

<h2 id="sensor-comparison">05｜横向对比</h2>

| 品牌 / 产品 | 门状态检测 | 锁体位置校准 | 异常反馈 / 备注 |
|---|---|---|---|
| August Smart Lock + DoorSense | DoorSense 门状态检测；Connected by August / Yale Access 一节的排障说明提到磁场与读数的关系 | Lock 与 DoorSense 可联合校准 | 磁场环境变化可能影响读数；官方建议将外壳向锁体方向移近后重新校准 |
| Tedee Door Sensor（兼容 PRO、GO、GO2）+ GO / PRO | 独立 Door Sensor；官方说明涉及传感器与磁体之间的距离判断及门状态校准 | GO / PRO 有锁体旋转范围校准 | 门状态校准与锁体旋转范围校准是不同流程 |
| SwitchBot Lock | 磁体检测门开/关 | 记录上锁/解锁位置 | 官方提供卡滞排查、电池和重新校准说明；另有 App 状态与实际情况不一致的排查指引，注明 App 8.4+、固件 6.8+ |
| SwitchBot Lock Pro | 官方提供门状态查看及磁体安装说明 | 记录上锁/解锁位置 | 磁体水平距离 20–40 mm；该磁体安装页未提及磁体方向；不将 Lock 专属故障说明自动扩展到 Lock Pro |
| Nuki Smart Lock + Door Sensor | Door Sensor 的安装和排障资料适用于 Smart Lock 3.0 及更新型号；通过不同门状态下的磁场强度识别门状态 | motor-blocked 页面未描述锁体位置校准 | motor-blocked 页面未区分 Smart Lock 型号；重新校准建议对应手动上锁无需用力的情形，有阻力时应先排除阻力；Smart Lock 2.0 的内置传感器（beta）与外置 Door Sensor 不同 |

## 06｜待验证问题与未公开信息

以下问题不在缺少证据时作推断：

1. 各品牌锁体内部是否采用编码器、霍尔传感器、磁性角度传感器或其他位置检测器件。
2. 各品牌如何将电机运行、旋转位置或机械阻力转换为 Jammed / Motor blocked 等异常提示。
3. 各品牌是否检测锁舌实际伸出长度，以及是否存在独立于旋转位置的锁舌到位反馈。
4. 不同门厚、门框结构、锁芯类型、多点锁机构和门体变形对检测准确性的量化影响。
5. 各品牌传感器的采样频率、阈值、滤波、误差范围和失效安全策略。

**当前结论：** 官方资料足以确认若干智能锁产品通过磁体与传感器配对关系识别门状态，并通过锁体校准建立上锁与解锁的位置参考；不同品牌对检测依据的公开描述并不相同。现有公开资料不足以还原各品牌锁体内部的完整传感器架构或算法。


<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  相关设计分支：<a href="/zh/design-guide#branch-3" style="color: #2563eb; text-decoration: underline;">分支 3: 动力基准与力矩指标</a> · <a href="/zh/retrofit-index" style="color: #2563eb; text-decoration: underline;">改装设计全景索引树</a> · <a href="/zh/sources-confidence" style="color: #2563eb; text-decoration: underline;">数据可信度分级体系</a>
</div>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/zh/torque-current-estimate" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 上一步</a>
  <a href="/zh/drive-protection" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">下一步: 5. 保安全与合规 &rarr;</a>
</div>
