---
title: "电机扭矩、转速与工作电流工程估算模型 (Torque & Current Estimate)"
description: "阐述后装智能门锁电机动力学估算模型：基于 3.7V 锂电池供电与综合传动效率 η=35% 的工作电流推导、五大典型工况力矩与减速比假设（全标 工程假设工程假设）。"
slug: "torque-current-estimate.html"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回后装设计参考指南 (Design Guide)
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">POWERTRAIN-MODEL · CC BY 4.0</span>
</div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">第 3 步 / 共 7 步 (研发闭环流程)</span>
  <a href="/zh/site-map" style="color: #cbd5e1; text-decoration: underline;">查看全站 7 步地图 →</a>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Engineering Hypothesis · 工程假设理论推算模型
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">电机扭矩、转速与工作电流理论推导模型</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    本子页详细记录后装智能锁电机与传动机构的选型计算逻辑。本页所有推导数值<b>全量标定为 工程假设（理论推算）</b>，仅为硬件选型与电源供电方案提供量级参考，不作为绝对实测保证。
  </p>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  【本页重点】：建立电机在不同电池电压下的转速-扭矩-电流推导模型，预留足够过载储备以防门扇形变卡死。
</div>

<h2 id="derivation-formula">1. 动力学理论推导公式与基准假设</h2>

<div style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">核心推导模型</h3>
  <div style="font-size: 0.88rem; color: #334155; line-height: 1.8; background: #ffffff; padding: 16px; border-radius: 6px; border: 1px solid #cbd5e1; margin-bottom: 14px;">
    <p style="margin: 0 0 10px;"><b>1. 机械角速度定义：</b><br/>
      <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">&omega; = (2&pi; &times; n) / 60 &asymp; 0.10472 &times; n (rad/s)</code><br/>
      <span style="font-size: 0.82rem; color: #64748b;">其中 n 为末级输出轴转速 (rpm)。示例代入：当 n = 10 rpm 时，&omega; = 2 &times; 3.1415926 &times; 10 / 60 &asymp; 1.0472 rad/s。</span>
    </p>
    <p style="margin: 0 0 10px;"><b>2. 机械输出功率：</b><br/>
      <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">P<sub>mech</sub> = T &times; &omega; = T &times; (2&pi; &times; n / 60) (W)</code><br/>
      <span style="font-size: 0.82rem; color: #64748b;">其中 T 为输出扭矩 (N&middot;m)。示例代入：当 T = 1.2 N&middot;m、n = 10 rpm 时，P<sub>mech</sub> = 1.2 &times; 1.0472 &asymp; 1.2566 W。</span>
    </p>
    <p style="margin: 0 0 10px;"><b>3. 电机输入电气功率：</b><br/>
      <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">P<sub>elec</sub> = P<sub>mech</sub> / &eta;<sub>total</sub> (W)</code><br/>
      <span style="font-size: 0.82rem; color: #64748b;">其中 &eta;<sub>total</sub> 为电机与齿轮箱综合传动效率（设计建议取基准 35% 即 0.35）。P<sub>elec</sub> = 1.2566 / 0.35 &asymp; 3.590 W。</span>
    </p>
    <p style="margin: 0;"><b>4. 系统工作电流估算：</b><br/>
      <code style="font-size: 0.95rem; font-weight: 700; color: #0f172a;">I<sub>est</sub> = P<sub>elec</sub> / V<sub>bat</sub> = (T &times; 2&pi; &times; n) / (60 &times; &eta;<sub>total</sub> &times; V<sub>bat</sub>) (A)</code><br/>
      <span style="font-size: 0.82rem; color: #64748b;">其中 V<sub>bat</sub> 为锂电池工作电压平台（基准 3.7 V）。代入计算：I<sub>est</sub> = 3.590 W / 3.7 V &asymp; 0.970 A (约 0.97 A)。</span>
    </p>
  </div>
  <div style="background: #ffffff; border-left: 4px solid #f59e0b; padding: 12px 14px; margin-top: 10px; font-size: 0.84rem; color: #475569;">
    <b>基准工程假设参数：</b><br/>
    1. 供电电压基准：<code>V<sub>bat</sub> = 3.7 V</code>（标称锂聚合物或 18650/14500 锂电池带载中值平台）。<br/>
    2. 综合动力总成效率：<code>&eta;<sub>total</sub> = 35%</code>（包含电机电磁效率约 60% 与减速箱传动效率约 58%，即 0.60 &times; 0.58 &asymp; 0.35）。<br/>
    3. 可信度定级：<b>全量标定为工程假设</b>。
  </div>
</div>

<h2 id="model-calculation-table">2. 五大典型工况推导结果速查表 (工程参数区块)</h2>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 完全; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工况场景</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">输出扭矩 (N·m)</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">转速 (rpm)</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">机械功率 (W)</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">3.7V / η=35% 估算电流</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">参数性质与可信度</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">欧标单点基础版</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.2</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 rpm (~6s/圈)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.26 W</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">约 0.97 A</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size:0.75rem; color:#64748b; font-weight:600;">工程计算模型</span> <b style="color: #d97706;">[工程假设]</b></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">标准欧标增强版</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.5</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 rpm (~6s/圈)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.57 W</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">约 1.21 A</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size:0.75rem; color:#64748b; font-weight:600;">工程计算模型</span> <b style="color: #d97706;">[工程假设]</b></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">大扭矩抗阻版</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2.0</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 rpm (~6s/圈)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2.09 W</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">约 1.62 A</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size:0.75rem; color:#64748b; font-weight:600;">工程计算模型</span> <b style="color: #d97706;">[工程假设]</b></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">高速开锁工况</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.5</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">20 rpm (~3s/圈)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">3.14 W</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">约 2.43 A</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size:0.75rem; color:#64748b; font-weight:600;">工程计算模型</span> <b style="color: #d97706;">[工程假设]</b></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">低速重载多点版</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">3.0</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">5 rpm (~12s/圈)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.57 W</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #0f172a;">约 1.21 A</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><span style="font-size:0.75rem; color:#64748b; font-weight:600;">工程计算模型</span> <b style="color: #d97706;">[工程假设]</b></td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="empirical-benchmarks">3. 经验参考与极端工况声明</h2>

<div class="fact-card" style="background: #f8fafc; border-left: 4px solid #64748b; padding: 16px; border-radius: 4px; margin-bottom: 16px;">
  <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
    <span style="font-family: monospace; font-weight: 700; font-size: 0.85rem; color: #475569;">fact-torque-motor-blog-estimate</span>
    <span style="background: #f1f5f9; color: #475569; font-size: 0.75rem; font-weight: 700; padding: 2px 8px; border-radius: 4px;">二手参考 (厂商博客/低可信)</span>
  </div>
  <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 4px;">微电机厂经验参考力矩</div>
  <div style="font-size: 0.85rem; color: #334155;">
    电机厂商博客通常指出：闩锁运行阻力约 0.3~0.6 N·m，死栓运行阻力约 0.8~1.5 N·m。此数值不考虑门变形卡阻，仅作前期选型量级参考。
  </div>
</div>

<div class="fact-card" style="background: #fffbeb; border-left: 4px solid #d97706; padding: 16px; border-radius: 4px; margin-bottom: 24px;">
  <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
    <span style="font-family: monospace; font-weight: 700; font-size: 0.85rem; color: #b45309;">fact-torque-weathered-door-pending</span>
    <span style="background: #fef3c7; color: #b45309; font-size: 0.75rem; font-weight: 700; padding: 2px 8px; border-radius: 4px;">未获取 (缺少实测)</span>
  </div>
  <div style="font-size: 0.95rem; font-weight: 700; color: #0f172a; margin-bottom: 4px;">老旧受潮门扇下沉卡阻实测力矩</div>
  <div style="font-size: 0.85rem; color: #334155;">
    门扇受温差湿胀影响下垂或扣盒错位擦框时，所需克服的摩擦力矩可能急剧上升至 3.5~5.0 N·m 以上，目前行业缺乏公开权威的实测统计曲线，标记为待核实测。
  </div>
</div>

<div style="margin-top: 24px; padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  相关设计分支：<a href="/zh/design-guide#branch-3" style="color: #2563eb; text-decoration: underline;">分支 3: 动力基准与力矩指标</a> · <a href="/zh/design-guide#branch-4" style="color: #2563eb; text-decoration: underline;">分支 4: 电机驱动与减速比</a> · <a href="/zh/sources-confidence" style="color: #2563eb; text-decoration: underline;">数据可信度分级体系</a>
</div>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/zh/dimension-reference" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 上一步</a>
  <a href="/zh/state-sensing" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">下一步: 4. 设计传感与安装适配 &rarr;</a>
</div>


## 动力与扭矩全景工程对照表 (Torque Benchmark Tables)

> **工程假设与免责声明：** 下列数值作为研发选型与电机齿轮箱参数计算的工程参考基准，各品牌测试口径不同（电机轴 / 减速箱 / 锁芯接口），不构成对任意实物门锁安装可行性的绝对保证。任何一方来源为“待核 / 未获取 / 工程假设”的，结果行同样标“待核”。未标注第三方测试出处的数值均列为工程假设或待核。

### 表 A：17 个锁族门锁侧阻力扭矩需求基准 (Lock Resistance Baseline)

| 锁族编号与锁型体系 | 典型回转阻力范围 | 扭矩类型与条件 | 来源等级 | 来源出处 |
| :--- | :---: | :--- | :---: | :--- |
| `euro-cylinder-mortise` 欧标插芯锁体 (Euro Profile Mortise) | **0.8 ~ 1.5 N·m** | 回转驱动锁芯拨桃 (闩锁运行 0.3~0.6 N·m，死栓 0.8~1.5 N·m) | **官方资料** | [din-18251](https://globallocksummary.pages.dev/zh/standards/din-18251) |
| `multipoint-upvc` 欧标多点联动防盗锁 (Multipoint Lock) | **1.2 ~ 1.8 N·m** | 克服 3~5 个蘑菇头偏心锁点摩擦力与胶条压力 | **官方资料** | [en-12209](https://globallocksummary.pages.dev/zh/standards/en-12209) |
| `us-deadbolt` 美标 ANSI 单缸插销死锁 (US Deadbolt) | **0.6 ~ 1.2 N·m** | 单插销死栓伸缩回转阻力 | **官方资料** | [ansi-a156-36](https://globallocksummary.pages.dev/zh/standards/ansi-a156-36) |
| `us-mortise` 美标重型插芯锁 (US Mortise Lock) | **1.2 ~ 1.8 N·m** | 重载弹簧与双舌回转驱动 | **官方资料** | [ansi-a156-13](https://globallocksummary.pages.dev/zh/standards/ansi-a156-13) |
| `us-bored-lever` 美标圆柱锁/管形把手锁 (US Cylindrical/Bored) | **0.4 ~ 0.8 N·m** | 斜舌回缩机构扭矩 | **官方资料** | [ansi-a156-2](https://globallocksummary.pages.dev/zh/standards/ansi-a156-2) |
| `jp-miwa-case` 日式插芯锁体 (MIWA LA/MA/LD) | **0.4 ~ 0.8 N·m** | 精密弹子锁芯轻回转阻力 | **官方资料** | [jp-jis-a4702](https://globallocksummary.pages.dev/zh/standards/jp-jis-a4702) |
| `au-deadlatch` 澳式表面安装活舌死锁 (Lockwood 001) | **1.2 ~ 1.8 N·m** | 双扣大旋钮弹簧负载阻力 | **工程假设** | 待核 (依据五金机械尺寸推算) |
| `nordic-oval-cylinder` 北欧斯堪的纳维亚椭圆锁芯 (Nordic Oval) | **0.6 ~ 1.2 N·m** | 传动拨叉驱动锁体阻力 | **工程假设** | 待核 (依据北欧常规模具推算) |
| `swiss-round-cylinder` 瑞士圆柱形锁芯 (Swiss Round RZ 22mm) | **0.6 ~ 1.2 N·m** | 拨片直接驱动锁体阻力 | **工程假设** | 待核 (依据瑞士模具推算) |
| `uk-oval-cylinder` 英标椭圆锁芯锁 (UK Oval Cylinder) | **0.8 ~ 1.4 N·m** | 拨桃驱动单点死栓 | **工程假设** | 待核 (依据英标锁具估算) |
| `uk-5-lever-mortice` 英标五叶片插芯锁 (BS 3621 5-Lever) | **1.5 ~ 2.4 N·m** | 叶片抬升与大主栓推动阻力 | **二手参考** | 待核 (BS 3621 合规锁体台架测试) |
| `rim-nightlatch` 英美式表面安装碰锁 (Rim Nightlatch) | **0.8 ~ 1.5 N·m** | 弹簧斜舌强力回缩阻力 | **工程假设** | 待核 (依据锁厂技术手册) |
| `sg-hdb-mortise` 新加坡组屋主门插芯锁 (Singapore HDB) | **1.0 ~ 1.6 N·m** | 双快锁体/偏心主栓联动 | **工程假设** | 待核 (实地工单平均) |
| `sg-metal-gate-lock` 新加坡金属防盗闸门锁 (Metal Gate Lock) | **1.0 ~ 1.6 N·m** | 双面偏心钥匙传动 | **工程假设** | 待核 (实地工单平均) |
| `in-mortise-rim` 印度/南亚主流插芯与碰锁 | **1.2 ~ 2.0 N·m** | 铜质/铁质公差较大锁体摩擦 | **工程假设** | 待核 (南亚市场调研) |
| `kr-pushpull-mortise` 韩式推拉直驱电子锁插芯 | **未获取** | 内部步进离合器阻力 | **未获取** | 未获取 |
| `padlock-hasppad` 挂锁与搭扣总成 (Padlock & Hasp) | **未获取** | 非入户门锁具，不适用旋转驱动 | **未获取** | 未获取 |

### 表 B：12 款主流后装锁标称扭矩与驱动条件 (Competitor Rated Torques)

| 后装锁品牌与型号 | 标称工作扭矩 | 扭矩类型与测试条件 | 测量基准点 | 来源等级 | 来源出处 |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **Nuki Smart Lock 3.0 / 3.0 Pro** | **≥ 1.2 N·m** | 标称工作扭矩 | 锁芯接口 | **官方资料** | [nuki.io](https://nuki.io) |
| **Nuki Smart Lock 4.0 Pro** | **≥ 1.2 N·m (堵转 1.5)** | 标称工作扭矩 (堵转 1.5 N·m) | 锁芯接口 | **官方资料** | [nuki.io](https://nuki.io) |
| **Nuki Smart Lock Ultra** | **≥ 1.8 N·m** | 标称工作扭矩 | 减速箱输出 | **二手参考 (厂商宣传直驱减速总成实测，未见原始记录)** | [](https://nuki.io/en/smart-lock-ultra/) |
| **Tedee PRO (官方标称)** | **2.0 N·m** | 官方标称额定扭矩 | 锁芯接口 | **官方资料** | [](https://tedee.com/product/tedee-black-smart-lock/) |
| **Tedee PRO (2022博文测试)** | **1.2 ~ 1.5 N·m** | 博文实测动态扭矩 | 锁芯接口 | **二手参考 (文章称实测，未见原始记录)** | [](https://tedee.com/smart-locks-compared/) |
| **Tedee GO** | **≥ 1.6 N·m** | 标称工作扭矩 | 锁芯接口 | **官方资料** | [tedee.com](https://tedee.com) |
| **Tedee GO2** | **≥ 1.6 N·m** | 标称工作扭矩 | 锁芯接口 | **官方资料** | [](https://tedee.com/product/tedee-go2-cylinder-bundle/) |
| **LOQED Touch Smart Lock** | **≥ 2.0 N·m** | 标称工作扭矩 | 减速箱输出 | **官方资料** | [shelly-loqed-smart-locks](https://www.shelly.com/pages/shelly-loqed-smart-locks) |
| **SwitchBot Lock Pro** | **≥ 1.6 N·m** | 标称工作扭矩 | 锁芯接口 | **官方资料** | [www.switch-bot.com](https://www.switch-bot.com) |
| **Danalock V3** | **≥ 1.5 N·m** | 标称工作扭矩 | 锁芯接口 | **二手参考 (文章称实测，未见原始记录)** | [](https://tedee.com/smart-locks-compared/) |
| **Yale Linus L2** | **≥ 1.6 N·m** | 标称工作扭矩 | 锁芯接口 | **官方资料** | [www.yalehome.com](https://www.yalehome.com) |
| **August Wi-Fi Smart Lock** | **未获取** | 未获取 | 未获取 | **未获取** | 未获取 |
| **Level Bolt** | **未获取** | 未获取 | 未获取 | **未获取** | 未获取 |
| **Yale Linus L1 (历史型号)** | **1.2 N·m** | 标称工作扭矩 | 锁芯接口 | **二手参考 (文章称实测，未见原始记录)** | [](https://tedee.com/smart-locks-compared/) |

### 表 C：动力总成余量匹配对照表 (Powertrain Margin Matrix)

> **计算规则：** 匹配比值 = 后装锁标称工作扭矩 ÷ 锁族需求上限阻力。比值 ≥ 1.0 代表理论动力储备充足；< 1.0 代表遇重载或密封胶条硬化时存在堵转卡滞风险。工程假设，不构成兼容性结论，各品牌测试口径不同。

| 门锁类型 / 需求阻力上限 | 推荐适配后装锁型号 | 动力余量比值 (标称 ÷ 需求) | 传动余量评价与工程提示 | 结论状态 | 判定依据 |
| :--- | :--- | :---: | :--- | :---: | :--- |
| 美标单缸死锁 (上限 1.2 N·m) | Tedee PRO (2.0 N·m) | **1.67** | 储备充裕，满足正常工况 | **已覆盖** | 双向官方来源 |
| 美标单缸死锁 (上限 1.2 N·m) | Nuki 3.0 / 4.0 (1.2 N·m) | **1.00** | 临界余量，安装必须校准扣盒间距 | **已覆盖** | 双向官方来源 |
| 美标单缸死锁 (上限 1.2 N·m) | Danalock V3 (1.5 N·m) | **1.25** | 储备良好 | <span style='color: #b45309; font-weight: 700;'>待核</span> | 后装锁为二手参考 |
| 美标单缸死锁 (上限 1.2 N·m) | August Wi-Fi (未获取) | **未获取** | 后装锁未公布标称扭矩 | <span style='color: #b45309; font-weight: 700;'>待核</span> | 后装锁数值未获取 |
| 欧标标准插芯锁 (上限 1.5 N·m) | Tedee PRO (2.0 N·m) | **1.33** | 满足 DIN 18251 标称回转需求 | **已覆盖** | 双向官方来源 |
| 欧标标准插芯锁 (上限 1.5 N·m) | Tedee GO / GO2 (1.6 N·m) | **1.07** | 标准余量 | **已覆盖** | 双向官方来源 |
| 欧标标准插芯锁 (上限 1.5 N·m) | Nuki Ultra (1.8 N·m) | **1.20** | 换芯直驱总成，动力刚度高 | <span style='color: #b45309; font-weight: 700;'>待核</span> | 后装锁为二手参考 |
| 欧标标准插芯锁 (上限 1.5 N·m) | Nuki 3.0 / 4.0 (1.2 N·m) | **0.80** | 低于 1.0，锁芯偏心摩擦时建议开启电机重试 | **已覆盖** | 双向官方来源 |
| 欧标多点联动防盗锁 (上限 1.8 N·m) | LOQED Touch (2.0 N·m) | **1.11** | 满足多点锁电动驱动 | **已覆盖** | 双向官方来源 |
| 欧标多点联动防盗锁 (上限 1.8 N·m) | Tedee PRO (2.0 N·m) | **1.11** | 需用户抬起把手释放天地钩预紧力 | **已覆盖** | 双向官方来源 |
| 欧标多点联动防盗锁 (上限 1.8 N·m) | Nuki 3.0 / 4.0 (1.2 N·m) | **0.67** | 严禁在未抬把手门扇上强制电动落锁 | **已覆盖** | 双向官方来源 |
| 日式插芯锁体 (上限 0.8 N·m) | SwitchBot Lock Pro (1.6 N·m) | **2.00** | 储备充足，旋转顺畅 | **已覆盖** | 双向官方来源 |
| 澳式活舌死锁 (上限 1.8 N·m) | Tedee PRO (2.0 N·m) | **1.11** | 理论可驱动，需评估旋钮摩擦力 | <span style='color: #b45309; font-weight: 700;'>待核</span> | 门锁需求为工程假设 |
| 新加坡组屋锁体 (上限 1.6 N·m) | SwitchBot / Tedee (1.6~2.0 N·m) | **1.00 ~ 1.25** | 满足常规双快锁体驱动 | <span style='color: #b45309; font-weight: 700;'>待核</span> | 门锁需求为工程假设 |
| 老旧受潮门/严重卡阻工况 (上限 3.5 N·m 待核) | 所有主流外装后装锁 (≤ 2.0 N·m) | **≤ 0.57** | 存在严重堵转卡死风险，必须先整改门体五金 | <span style='color: #b45309; font-weight: 700;'>待核</span> | 极端工况数值待核 |
