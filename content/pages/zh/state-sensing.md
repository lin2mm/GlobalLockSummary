---
title: "门锁状态感知与入扣传感方案工程分析 (State Sensing)"
description: "探讨后装智能门锁状态感知与入扣检测方案：四维状态真值表、多点锁单个传感局限、四大入扣传感技术对比、四态电阻编码原理及 FPC 尾巴验证计划（全标 工程假设工程假设）。"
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

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Engineering Hypothesis · 可信度 D（工程假设）
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">门锁状态感知与入扣传感方案工程分析</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    后装智能锁的一大工程痛点在于“误报已锁”。本页面系统分析输出轴位置、门位、锁舌入扣与抬把手状态的组合判定逻辑。本页所有方案与对比<b>全量标定为可信度 D（工程假设）或可信度 E（未获取/待核）</b>，不作为确定性结论。
  </p>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  【本页重点】：根据门缝间隙选择门磁霍尔或陀螺仪姿态算法，杜绝假锁或虚掩上锁的安全误判隐患。
</div>

<h2 id="truth-table">1. 状态真值表：四维状态与“可否报告已锁”判定</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  仅凭电机旋钮转动到设定角度，工程上不建议得出“门已锁好”的结论。严谨的状态感知必须融合<b>输出轴绝对位置</b>、<b>门位（开/关）</b>、<b>锁舌是否到位伸入扣盒（入扣）</b>以及<b>多点锁抬把手就绪状态</b>四个维度：
</p>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 完全; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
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
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">❌ 应严格避免报告已锁 (报警)</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">S3</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">已打到位</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">关门</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">未入扣</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">—</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">锁舌顶在门框外（虚锁）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">❌ 应严格避免报告已锁 (极危险)</td>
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

<h2 id="sensor-comparison">2. 入扣传感技术候选方案对比 (工程倾向)</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  下表列出适用于门框扣盒内的四大候选入扣检测方案。当前工程倾向为：<b>微动开关或弹性探针作主证据，压力传感仅作辅助</b>。所有方案均标记为可信度 D（工程假设）：
</p>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 完全; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">方案名称</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">物理工作原理</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">核心优势</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">潜在工程风险</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">台架需验证项目</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">1. 封闭式微动开关</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">锁舌推入扣盒底面，物理触碰杠杆滑片触发弹簧触点</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">通断边界明确；功耗为零（常开/中断唤醒）；抗电磁干扰强</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">机械触点可能疲劳；扣盒内若有木屑粉尘可能卡死杠杆</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 万次机械寿命台架；粉尘喷涂阻滞测试</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">2. 弹性金属探针</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">双探针或弹片被金属锁舌端面压合形成闭合回路</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">结构极其扁平；可直接贴合在浅扣盒底部</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">探针表面氧化会导致接触电阻剧增；锁舌表面喷漆绝缘导致失效</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">盐雾腐蚀后接触电阻；不同表面处理锁舌兼容性</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">3. 薄膜压力传感器</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">压敏电阻薄膜（FSR），阻值随锁舌挤压力增大而下降</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">厚度小于 0.5 mm；无机械运动部件，不产生撞击机械声</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">锁舌到位时若仅仅虚掩轻触，压力可能不足；长期受压存在漂移</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">不同温湿度下静态压力衰减曲线；锁舌轻触边界阈值</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">4. 电感涡流式接近传感</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">微型高频线圈检测金属锁舌接近时产生的涡流损耗阻尼</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">完全无物理接触，零机械磨损；绝对防尘防水</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">待机需周期性脉冲振荡，静态功耗偏高；对非铁磁金属灵敏度差异大</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">纽扣电池供电下脉冲占空比与平均待机电流测试</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="resistor-coding">3. 四态电阻编码设计原则 (区分断线与短路)</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  在门框模块与扣盒传感器之间，如果仅使用简单的两线常开触点，线路被暴力剪断时将呈现为“无限大电阻”，与“锁舌未入扣（开路）”在电学上完全无法区分；线路被雨水浸泡短路时将呈现为“零欧姆”，与“锁舌入扣（闭合）”完全无法区分。
</p>
<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">四态电阻编码原则</h3>
  <ul style="font-size: 0.86rem; color: #334155; line-height: 1.7; margin-bottom: 0;">
    <li><b>设计架构：</b>传感器端串并联两个参考电阻（内嵌在扣盒端部），单片机 ADC 引脚通过上拉电阻采样回路电压。</li>
    <li><b>状态 1（开关闭合 / 锁舌完全入扣）：</b>仅串联电阻接入，回路阻值为基准阻值 R1，ADC 读取第一特征窗口。</li>
    <li><b>状态 2（开关断开 / 锁舌未入扣）：</b>串联与并联电阻同时接入，回路阻值为 R1 + R2，ADC 读取第二特征窗口。</li>
    <li><b>状态 3（引线断开 / FPC 尾巴断裂）：</b>回路处于绝对开路，阻值趋近无穷大，ADC 被上拉至电源轨，判定为“线路破坏断线”。</li>
    <li><b>状态 4（引线短路 / 水汽导通）：</b>回路被直接搭接短路，阻值趋近于零，ADC 下拉至地平面，判定为“线路短路故障”。</li>
  </ul>
  <p style="font-size: 0.80rem; color: #64748b; margin-top: 8px; margin-bottom: 0;">
    注：本站坚持工程通用原则，不指定具体阻值数值，硬件工程师可根据低功耗与抗噪要求选取 10kΩ 至 100kΩ 量级匹配。
  </p>
</div>

<h2 id="fpc-validation-plan">4. FPC 柔性印制电路尾巴验证计划</h2>

<p style="font-size: 0.90rem; color: #334155; line-height: 1.6;">
  若传感器置于门框扣盒内，信号需要通过薄膜 FPC 柔性排线引出门缝。该方案面临严酷的机械与环境应力，需开展以下台架验证（结论与通过标准待台架数据确定）：
</p>

<ol style="font-size: 0.88rem; color: #334155; line-height: 1.7; margin-bottom: 24px;">
  <li><b>锁舌长期剪切撞击试验：</b>模拟门扇被大风吹关或暴力关门时，锁舌前角对 FPC 边缘的剪切冲击；测试在 5 万次关门循环后铜箔阻值变化与绝缘皮破损情况；通过标准待台架确定。</li>
  <li><b>门缝极限公差与挤压试验：</b>欧洲门缝常见 2.5–4.5 mm，但变形门门缝可能收缩至 1.0 mm。测试在此极限厚度下 FPC 是否被门扇压扁阻断；通过标准待台架确定。</li>
  <li><b>材料耐候与阻燃性试验：</b>测试聚酰亚胺（PI）基材在零下 25°C 低温脆化开裂临界点与 60°C 暴晒软化粘连；通过标准待台架确定。</li>
  <li><b>防火门密封完整性影响：</b>加装贯穿门缝的排线是否会破坏遇热膨胀防火胶条（Intumescent strip）的发泡闭合，需对照 EN 1634-1 进行专项耐火测试评估；通过标准待台架确定。</li>
</ol>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  相关设计分支：<a href="/zh/design-guide#branch-3" style="color: #2563eb; text-decoration: underline;">分支 3: 动力基准与力矩指标</a> · <a href="/zh/retrofit-index" style="color: #2563eb; text-decoration: underline;">改装设计全景索引树</a> · <a href="/zh/sources-confidence" style="color: #2563eb; text-decoration: underline;">数据可信度分级体系</a>
</div>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/zh/torque-current-estimate" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 上一步</a>
  <a href="/zh/drive-protection" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">下一步: 5. 保安全与合规 &rarr;</a>
</div>
