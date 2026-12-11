---
title: "门框传感模块供电与近场无线握手工程分析 (Frame Module)"
description: "探讨后装智能门锁门框独立传感模块的工程设计：电池供电与微瓦功耗估算方法模板、BLE 与 Thread 近场通信技术对比、握手失败降级策略及双向配对安全规范（全标 工程假设工程假设）。"
slug: "frame-module.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回工程师设计要点 (Design Guide)
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">FRAME-COMMUNICATIONS · CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Engineering Hypothesis · 可信度 D（工程假设）
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">门框传感模块供电与近场无线握手工程分析</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    若将锁舌入扣与门位传感置于门框侧，如何保证门框独立电池长效运行以及与主锁间高可靠低功耗握手是系统成败关键。本页<b>全量标定为可信度 D（工程假设）或可信度 E（未获取/待核）</b>，给出方法模板与参数清单，不作定论。
  </p>
</div>

<h2 id="power-budget">1. 供电与续航估算方法模板</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  门框模块必须依赖极小体积的原电池（如 CR2032 或 CR2450 锂锰纽扣电池，或 1/2 AA 亚硫酰氯电池）维持长久续航。严谨的续航分析必须分解为以下五个核心输入维度：
</p>

<ul style="font-size: 0.88rem; color: #334155; line-height: 1.7; margin-bottom: 18px;">
  <li><b>输入 1：电池标称容量与降额系数 (C_eff)：</b>如标称 220 mAh 纽扣电池在脉冲放电与低温环境下的有效容量折减（通常按 60%~75% 降额）。</li>
  <li><b>输入 2：静态深度休眠电流 (I_sleep)：</b>包含单片机低功耗 RTC 运行、上拉漏电与电源 LDO 静态静态电流（通常控制在 1.5~3.5 µA）。</li>
  <li><b>输入 3：开门与入扣事件频率 (N_events)：</b>按家庭每日进出循环次数设定（例如日均 20 次至 40 次事件）。</li>
  <li><b>输入 4：传感回路激活瞬态电流与时间 (I_sense, t_sense)：</b>锁舌闭合触发瞬间 ADC 采样与四态阻值判定耗时（例如 100 µs，峰值 1.2 mA）。</li>
  <li><b>输入 5：近场无线唤醒与广播电流 (I_tx, t_tx)：</b>向主锁发送状态数据包并接收确认应答的射频能耗（例如 15 mA，持续 8 ms）。</li>
</ul>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">功耗计算模型公式 (占位示例模板)</h3>
  <p style="font-size: 0.88rem; color: #334155; line-height: 1.6;">
    平均日耗电量估算公式：<br/>
    <code>Q_day = (I_sleep × 24h) + N_events × (I_sense × t_sense + I_tx × t_tx)</code><br/>
    理论续航寿命：<br/>
    <code>Life_days = C_eff / Q_day</code>
  </p>
  <div style="background: #ffffff; border-left: 4px solid #f59e0b; padding: 10px 14px; font-size: 0.82rem; color: #78350f;">
    <b>重要工程声明：</b>上述变量数值纯属占位推算示例，电池自放电率、温度跌落和射频重传次数对实际结果影响极大，具体续航时长标记为<b>待台架实测（工程假设/待实测）</b>，不承诺确切年限。
  </div>
</div>

<h2 id="wireless-handshake">2. 门锁与门框近场握手方案对比</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  主锁与门框模块相距仅 5–20 mm，但由于门扇处于金属/木质遮蔽边缘，近场通信需兼顾超快响应与毫安级峰值控制：
</p>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 完全; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">通信候选方案</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">物理层与协议机制</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">功耗与延迟表现</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工程落地风险</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">可信度级别</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">1. 专有 2.4GHz 快速广播</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">无连接广播通道（BLE Advertising），带滚动加密序列号</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">单次发送仅需 3–5 ms；门框发射电流极低</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">无底层 ACK 确认机制，单次丢包会导致状态更新丢失</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 D（工程假设）</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">2. BLE 定向长连接 / L2CAP</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">保持大连接间隔（如 1 秒）的保活通道，事件触发瞬时交互</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">具有底层链路层重传保证；连接建立后响应快</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">定期周期性射频保活显著加剧门框纽扣电池静态损耗</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 D（工程假设）</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">3. Thread / CoAP 终端节点</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">802.15.4 SED（Sleepy End Device），直挂家庭 Mesh 网络</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">天然融入 Matter-over-Thread 生态网络体系</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">协议栈固件尺寸大；配网流程复杂；峰值发射电流高</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 D（工程假设）</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">4. 门缝近场电感 / NFC 耦合</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">主锁端发射交变磁场，门框无源/半无源反向散射传输</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">门框甚至可实现免电池运行（无线能量传输）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">对门缝对齐偏差容忍度极低（>15mm 即严重衰减）；受金属门影响</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 E（未获取/待核）</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="degradation-safety">3. 握手失败降级策略与安全注意事项</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">通信异常降级策略</h3>
  <ul style="font-size: 0.88rem; color: #334155; line-height: 1.7;">
    <li><b>超时降级：</b>主锁发起关门锁止后，若 2 秒内未收到门框“入扣确认”，应严格避免上报已锁，主锁 UI 呈现“未验证/离线警告”。</li>
    <li><b>离线推断原则：</b>在门框模块离线或丢包期间，主锁仅可根据自身输出轴绝对编码器报告“电机轴已到位”，应严格避免对外宣告“门已安全锁好”。</li>
  </ul>
  <h3 style="font-size: 1.05rem; color: #0f172a; margin-top: 14px;">三项安全与固件合规设计准则</h3>
  <ol style="font-size: 0.88rem; color: #334155; line-height: 1.7; margin-bottom: 0;">
    <li><b>双向带外配对绑定：</b>门框模块出厂具备独立加密密钥，首次安装必须在主锁贴近状态下完成物理绑定，防止邻居门框串扰。</li>
    <li><b>单调递增计数器防重放：</b>状态报文必须携带单调递增的 Counter 与 AES-128-CCM 校验码，防止抓包重放“已入扣”虚假信号。</li>
    <li><b>安全无线固件升级 (OTA)：</b>门框模块若支持固件在线升级，必须具备基于椭圆曲线数字签名的固件验签机制，严防恶意篡改。</li>
  </ol>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  相关设计分支：<a href="/zh/design-guide#branch-4" style="color: #2563eb; text-decoration: underline;">分支 4: 电机驱动与减速比</a> · <a href="/zh/retrofit-index" style="color: #2563eb; text-decoration: underline;">改装设计全景索引树</a> · <a href="/zh/sources-confidence" style="color: #2563eb; text-decoration: underline;">数据可信度分级体系</a>
</div>

相关页面：[门框独立传感模组设计与微瓦功耗方案](/zh/doorframe-sensor-module.html)
