---
title: "智能锁硬件工程师设计要点与工程假设指南"
description: "面向智能锁与后装电机硬件研发工程师的 10 秒决策指南：锁型分类、关键量测、扭矩基准、电路动力参数估算与准入合规要点。"
layout: "default"
lang: "zh"
---

<div class="entry-page-intro" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.25rem 1.5rem; margin-bottom: 2rem;">
  <div style="font-size: 0.82rem; font-weight: 700; color: #475569; text-transform: uppercase; margin-bottom: 0.35rem;">智能锁产品与机械工程师入口 (PRODUCT PORTAL)</div>
  <div class="entry-page-purpose" style="font-size: 1.1rem; font-weight: 800; color: #0B1D47; margin-bottom: 0.75rem;">
    🎯 核心解决问题：我要设计、开发或改进一款智能锁（贯穿 7 步工程研发闭环）。
  </div>
  <p style="font-size: 0.9rem; color: #b45309; background: #fef3c7; border: 1px solid #fde68a; border-radius: 6px; padding: 0.6rem 0.85rem; margin: 0 0 1rem; line-height: 1.5; font-weight: 600;">
    本页定位：跨七步的工程设计要点与工程假设指南，不是七步中的某一步。按步骤进入，请回到研发流程。
  </p>
  <p style="font-size: 0.9rem; color: #334155; line-height: 1.6; margin: 0 0 1rem;">
    本页为硬件决策主入口：涵盖锁型工程分类、动力选型、传动公差、状态传感与准入安规，串联完整研发流程。
  </p>

  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 1.25rem;">
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">📋 研发立项前需准备的资料</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><strong>目标市场标准号</strong>：DIN 18251（欧标）、ANSI/BHMA A156（美标）、JIS（日标）</li>
        <li><strong>电机动力学边界</strong>：空载/堵转电流曲线、电池放电截止电压、最大阻尼扭矩裕量</li>
        <li><strong>机械配合基准</strong>：转接轴套（8mm/7mm/扁尾）公差、锁芯外露凸出量（>=3mm）</li>
      </ul>
    </div>
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">⚖️ 数据置信度与工程假设边界</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><strong>已验证标准</strong>：EN 179/1125 逃生红线、DIN 18251 物理开孔尺寸；</li>
        <li><strong>工程假设项</strong>：传动系统效率（假定 65%）、极限阻尼扭矩（假定 1.5 N·m）；</li>
        <li><strong>研发闭环保障</strong>：各项未获取公差或极端低温放电特性必须通过台架试验标定。</li>
      </ul>
    </div>
  </div>

  <div class="entry-page-nav-actions" style="display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center;">
    <a class="btn btn-primary" href="/zh/torque-current-estimate.html" style="text-decoration: none;">下一步：计算驱动参数 →</a>
    <a class="btn btn-secondary" href="/zh/competitors.html" style="text-decoration: none;">前置：看成熟后装锁总览 →</a>
    <a class="btn btn-secondary" href="/zh/site-map.html" style="text-decoration: none;">全站 7 步研发地图 →</a>
    <a class="back-home-link" href="/zh/index.html" style="font-size: 0.85rem; color: #64748b; text-decoration: underline; margin-left: auto;">← 返回首页</a>
  </div>
</div>

<div class="design-guide-container" style="max-width: 960px; margin: 0 auto; line-height: 1.6; color: #1e293b;">

  <div class="hero-summary" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
    <h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">⏱️ 10 秒工程师速查指南 (10-Second Executive Summary)</h2>
    <p style="margin: 0; font-size: 0.90rem; color: #334155;">
      后装锁方案并非“一把锁适配全球”；必须在<b>确认机械锁芯具备双向应急功能</b>、<b>区分单点与抬把手多点</b>，并<b>核对转接件与门缝净空</b>后方可安装。本页提炼 5 大核心设计分支，助您快速对齐硬件动力、电路与认证假设。
    </p>
  </div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">跨七步指导层 (研发闭环流程)</span>
  <a href="/zh/site-map" style="color: #cbd5e1; text-decoration: underline;">查看全站 7 步地图 →</a>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  【本页重点】：确立欧标、美标、日标三大主流锁体改装判定逻辑，坚决避开英式 5 拨杆与防火逃生门排他红线。
</div>

  <!-- 分支 1：先识别锁型 -->
  <section class="guide-branch" id="branch-1" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      <div style="margin-bottom:12px;"><a href="/zh/competitors" style="color:#2563eb; text-decoration:underline; font-weight:700;">⚡ 研发前置：看成熟后装锁 (Nuki/Tedee/Danalock/Yale) 如何适配与取舍 →</a></div>
1. 先识别锁型：3 大主流门锁类别 + 1 行专项排除
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>核心结论：</b>判断能否后装的第一步是识别机械机构驱动路径。欧标单点可通过夹爪或替换锁芯驱动；多点锁必须依赖人手抬把手预置锁点；非欧标需按截面选配转接法兰；专项机械锁与逃生门暂不支持直接后装。
    </p>
    
    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: 完全; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">类别</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">典型代表</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">动力与联动特征</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">后装可行性与方案</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">A. 欧标圆柱 + 单点插芯</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18251 / 18252 (17×33mm) <a href="/zh/euro-locks-catalog" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">转动 360°/720° 伸缩方舌；无需抬把手</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">✅ 原生支持；内旋钮夹爪或替换式智能锁芯</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">B. 多点联动锁 (MPL)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">uPVC / 复合门 (Winkhaus, FUHR) <a href="/zh/multipoint-locks" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">必须先人手上抬把手；中央入扣不代表锁点全到位</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #854d0e;">⚠️ 条件支持；电机仅锁定凸轮，人手必须抬把手</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">C. 非欧标圆柱体</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">北欧椭圆、瑞士 RZ Ø22、英标椭圆 <a href="/zh/locks/nordic-oval-cylinder" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a> <a href="/zh/locks/swiss-round-cylinder" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a> <a href="/zh/locks/uk-oval-cylinder" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">截面与定位螺孔不同；独立传动扁尾轴</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">✅ 需专用转接套件；靠专用底板与尾轴套筒适配</td>
          </tr>
          <tr style="background: #fef2f2;">
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600; color: #991b1b;">专项排除 (一律暂不支持)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #991b1b;">英式 5 拨杆、外装夜闩、自动多点、逃生/防火门 <a href="/zh/euro-locks-overview#safety-alert" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #991b1b;">无锁芯孔/纯杠杆、强力反冲弹簧、大行程高阻力或破坏法规</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #991b1b; font-weight: 600;">❌ 暂不支持；不支持直接后装，需单独专项工程评估</td>
          </tr>
        </tbody>
      </table>
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">🔍 展开工程细节：多点锁风险与逃生门设计准则</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        <ul>
          <li><b>多点锁假闭锁风险：</b>普通用户若未将门把手上抬到底，多点锁舌（上下钩舌/滚轮）未能完全落入扣盒，此时若电机直接驱动锁芯凸轮，可能因锁体内部联锁机构卡死而发生堵转；或者仅将中央主方舌锁闭而上下锁点悬空，无法抵抗翘撬。</li>
          <li><b>逃生门与防火门设计准则 (EN 179 / EN 1125 / EN 1634-1)：</b>欧标公共通道逃生门要求无钥匙按压把手即刻出逃。后装锁若采用死夹执手导致执手下压阻尼超标，或加装大体积电机妨碍闭门器完全闭合关紧，均属于重大消防违规。</li>
        </ul>
      </div>
    </details>
  </section>

  <!-- 分支 2：量 5 个数 -->
  <section class="guide-branch" id="branch-2" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      2. 量 5 个数：现场改造关键物理尺寸基准
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>核心结论：</b>常见失败原因包括物理干涉与力臂不对中。出厂前或上门前必须量准 5 个核心尺寸；扣盒口袋深度在欧洲多为定制安装，目前官方公开发表基准未获取，必须现场实测。
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: 完全; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">参数名称</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">公称定义与典型区间</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">关键量规要求与风险点</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">数据可信度</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">1. 锁芯内外半长 (A / B)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">以 M5 螺钉孔为中心；内侧 A + 外侧 B (如 30/30, 35/45 mm) <a href="/zh/dimension-reference#euro-cylinder" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">内侧凸出需 ≥3mm（夹持）或 ≤1mm（平贴背胶）</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #15803d; font-weight: 600;">A 级 (DIN 18252)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">2. 旋钮外径与外凸高</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">旋钮外径 Ø28–34 mm；外凸高度通常 18–28 mm <a href="/zh/dimension-reference#euro-mortise" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">内侧夹爪必须包裹外缘并不发生打滑干涉</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #0284c7; font-weight: 600;">B 级 (厂商实测)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">3. 背距与中心距 (Backset & PZ)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">背距 35/45/55/65 mm；中心距 PZ 72/92 mm（英国多点未获取，需实测） <a href="/zh/dimension-reference#euro-mortise" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a> <a href="/zh/dimension-reference#multipoint" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">窄背距 (<40mm) 存在电机外壳碰擦门框风险</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">B 级 (DIN) / E 级待核</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">4. 扣盒深度与锁舌端面宽</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">欧洲扣盒深度<b>未获取，需实测</b>；主锁舌宽约 10–12 mm</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">扣盒若有木屑或深度不足，主方舌顶底导致无法完全落锁</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309; font-weight: 600;">E 级 (未获取/需实测)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">5. 门缝净间隙 (Door Gap)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">门扇与门框间隙通常要求 2.5–4.5 mm <a href="/zh/dimension-reference#strike-box" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">间隙过小或下沉导致锁舌擦框，转动阻力剧增</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #15803d; font-weight: 600;">A 级 (工程标准)</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div style="font-size: 0.85rem; color: #1d4ed8; margin-bottom: 8px;">
      🔗 推荐工具：工程师上门实测登记请下载并打印 <a href="/zh/measure" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a> 与 <a href="/assets/templates/lock_measurement_template.csv" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a>。
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">🔍 展开测量细节：如何避免窄背距干涉？</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        测量背距（Backset，即门扇侧边缘到锁芯钥匙孔中心线的水平距离）时，若数值 ≤ 35 mm（常见于南欧铝合金窄边断桥铝门），智能锁主体（宽度通常为 55–60 mm）固定后其边缘将伸入门框裁口区域，关门时外壳直接砸在门框上。遇此情况必须选用窄条状后装机身或偏移转接板。
      </div>
    </details>
  </section>

  <!-- 分支 3：要多大力 -->
  <section class="guide-branch" id="branch-3" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      3. 要多大力：扭矩标准、实测文献与锁匠诊断排查
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>核心结论：</b>标准与主流厂商扭矩区间集中在 1.2–2.0 N·m。遇老旧门变形卡死时，其摩擦阻力呈非线性飙升（公开学术实测数据未获取）；工程上不建议靠电机盲目暴力死拧，必须执行标准锁匠四步排查流程。
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: 完全; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">扭矩指标 / 场景</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">典型数值 (N·m)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工程意义与约束</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">数据来源与置信度</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">EN 12209 钥匙操作最大扭矩</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">≤ 1.5 N·m <a href="/zh/sources/src-en-12209" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">合格插芯锁标准工作力矩上限（最小钥匙强度 2.5 N·m）</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">A 级 (EN 12209 正文摘要)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Nuki 官方标定扭矩</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2.0 N·m <a href="/zh/tedee-2022-smart-locks-compared#tedee-matrix" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">欧标后装锁标杆，兼顾部分胶条挤压与双圈阻力</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">B 级 (Nuki 官方规格)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Tedee 2022 文章评测横测</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">≥ 1.2 N·m (Tedee 称达 1.5 N·m) <a href="/zh/tedee-2022-smart-locks-compared#tedee-matrix" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">横评涵盖 Tedee, Nuki, Danalock, Yale Linus</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">C 级 (Tedee 横评文章)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Tedee GO2 官方额定扭矩</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.6 N·m <a href="/zh/tedee-2022-smart-locks-compared#tedee-matrix" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">干电池驱动欧标旋钮专用机型</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">B 级 (Tedee 官方规格)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">某电机厂博客经验参考</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">闩锁 0.3–0.6；死栓 0.8–1.5 N·m <a href="/zh/torque-current-estimate#empirical-benchmarks" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">错位时阻力更高；仅作行业规划量级参考</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #ca8a04;">C 级 (电机厂博客，低可信)</td>
          </tr>
          <tr style="background: #fffbeb;">
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">老旧门变形/卡死实测扭矩</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">未获取 (实测待核) <a href="/zh/torque-current-estimate#empirical-benchmarks" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">受季节温差与门扇下垂影响极大，目前无权威公开实测值</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309; font-weight: 600;">E 级 (未获取/需实测)</td>
          </tr>
        </tbody>
      </table>
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">🛠️ 展开锁匠卡阻排查四步法 (Locksmith Diagnostic Flow)</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        <ol style="margin: 0; padding-left: 18px;">
          <li><b>门开状态试转一次：</b>在门完全打开（处于门框外自由状态）时用机械钥匙转动。若此时旋钮顺畅（阻力 ≤0.3 N·m），说明锁体与锁芯机构健康，问题全在门框配合；若开门时转动即干涩，属于锁芯或锁体内齿轮卡阻。</li>
          <li><b>关门复验对比阻尼：</b>正常关门并锁死。若关门后转动明显发紧或需用力推拉门板才能转动钥匙，即可确诊为<b>“门扇密封胶条膨胀过盈”</b>或<b>“锁舌与扣盒错位摩擦”</b>。</li>
          <li><b>口红/标记笔涂色转印法：</b>在锁体方舌和斜舌顶部涂抹彩色粉笔或可擦记号笔，连续开关锁一次，观察门框金属扣板（Strike Plate）上的划痕摩擦区域，即可精确找出是扣盒上方下沉碰撞还是侧边干涉。</li>
          <li><b>查验合页紧固与扣板偏心螺丝：</b>紧固门框上铰链以纠正门扇下垂（Sagging）；微调多点锁偏心扣盒六角凸轮螺钉，调大 1.0–1.5 mm 间隙即可释放 40% 的密封阻尼。</li>
        </ol>
      </div>
    </details>
  </section>

  <!-- 分支 4：怎么设计 -->
  <section class="guide-branch" id="branch-4" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      4. 怎么设计：动力学、电路与控制工程假设
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>核心结论：</b>设定 1S 供电（3.7 V 标称）、传动链总效率 35%、目标转速 10 rpm（一圈约 6 秒）。根据 P = &tau; × &omega;，设计电流与速比如下表所示；必须在电路中设立 Kelvin 电流采样与硬件锁存防烧保护，遇卡阻报错位而非死拧。
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: 完全; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工况 / 目标扭矩</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">输出转速 (rpm)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">机械输出功率 (W)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">3.7V / η=35% 估算电流</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">减速比估算逻辑与可信度</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">欧标单点基础版 (1.2 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 rpm (~6秒/圈)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.26 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534;">约 0.97 A <a href="/zh/torque-current-estimate#model-calculation-table" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">速比 = 电机转速 ÷ 10 rpm | <b style="color: #d97706;">D 级 (工程假设)</b></td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">标准欧标增强版 (1.5 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 rpm (~6秒/圈)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.57 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534;">约 1.21 A <a href="/zh/torque-current-estimate#model-calculation-table" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">单点/顺畅多点推荐 | <b style="color: #d97706;">D 级 (工程假设)</b></td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">大扭矩抗阻版 (2.0 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">10 rpm (~6秒/圈)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2.09 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #854d0e;">约 1.62 A <a href="/zh/torque-current-estimate#model-calculation-table" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">电池内阻 <120mΩ | <b style="color: #d97706;">D 级 (工程假设)</b></td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">高速开锁工况 (1.5 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">20 rpm (~3秒/圈)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">3.14 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #dc2626;">约 2.43 A <a href="/zh/torque-current-estimate#model-calculation-table" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">放电倍率 ≥2C | <b style="color: #d97706;">D 级 (工程假设)</b></td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">低速重载多点版 (3.0 N·m)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">5 rpm (~12秒/圈)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">1.57 W</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534;">约 1.21 A <a href="/zh/torque-current-estimate#model-calculation-table" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">大减速比 (250:1+) | <b style="color: #d97706;">D 级 (工程假设)</b></td>
          </tr>
        </tbody>
      </table>
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">⚡ 展开电路要点与电流曲线控制逻辑</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        <ul>
          <li><b>电机选型与适用电压：</b>避免选用额定 6V/12V 的高内阻工业减速电机套用在 1S 锂电池上，必须选用定制低内阻 1S（工作区间 3.0V–4.2V）无核/空心杯或高品质直流有刷电机。</li>
          <li><b>Kelvin 四线采样与硬件锁存：</b>在 H 桥低边电阻采用 Kelvin 走线消除地平面共模纹波；驱动芯片须具备硬件过流锁存切断（Trip-point <500ms），不可只靠 MCU 轮询 ADC，防止软件死机时电机彻底烧毁。</li>
          <li><b>末级磁编码器 (Magnetic Absolute Encoder)：</b>编码磁环必须布置在<b>末级输出轴</b>上，不宜仅仅依赖电机轴霍尔计数；末级齿轮打齿、紧定螺钉松动或夹爪打滑时，末级编码器能直接反映旋钮真实物理角度。</li>
          <li><b>“门开顺畅、门关卡阻”逻辑识别：</b>通过陀螺仪/门磁比对开门与关门电流曲线。若检测到开门时轻载顺畅，而门闭合时未达目标角度即触发电流骤升，系统判定为<b>“门锁错位”并立即回退报警</b>，不可盲目加大占空比死拧；工程上不建议将中途堵转位置自学习为“已锁到位”。</li>
        </ul>
      </div>
    </details>
  </section>

  <!-- 分支 5：认证与生态 -->
  <section class="guide-branch" id="branch-5" style="margin-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      5. 认证与合规待核清单 (欧洲市场准入约束)
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>核心结论：</b>欧洲无线准入正面临无线网络安全强制落地；电池可拆卸法案即将全面生效；无线射频预认证模块能显著降低上市成本与合规周期，但 RED 指令并无直接“模块级授权”，整机仍需承担合规责任。
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: 完全; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">法规 / 认证项目</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">强制生效关键时间节点</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">核心工程要求</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工程属性与备注</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">RED + EN 18031 (网络安全)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2025 年 8 月起全面强制 <a href="/zh/retrofit-index#s7" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">物联网设备无线网络安全、隐私数据保护与防欺诈</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">强制性 CE 准入</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">欧盟 CRA (网络韧性法案) I 类</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">报告义务 2026-09-11；全面适用 2027-12-11 <a href="/zh/retrofit-index#s7" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">漏洞全生命周期管理、软件 SBOM、24h 漏洞强制上报</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">强制性欧盟法规</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">欧盟电池法案 (可更换要求)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2027-02-18 起强制生效 <a href="/zh/retrofit-index#s7" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">便携式电池必须由最终用户使用市售通用工具轻松拆卸与更换</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">结构设计必须预留电池仓</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">电池运输与电气安全</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">长期现行基准 <a href="/zh/retrofit-index#s7" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">UN 38.3 锂电池运输安全，IEC 62133-2 电芯与电池组安全认证</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534;">全球通行必备</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">Matter 生态准入路径</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">生态准入要求 <a href="/zh/retrofit-index#s6" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Matter-over-Thread 设备必须先通过 Thread 协议互操作认证</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #1d4ed8;">CSA 联盟规范</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">EN 16867 电子机电锁芯标准</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">自愿性标准 <a href="/zh/retrofit-index#s7" target="_blank" rel="noopener noreferrer" aria-label="在新标签页打开" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">↗</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">机电锁芯环境耐受、机械防破坏等级与钥匙卡片加密强度</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #475569;">自愿性认证</td>
          </tr>
        </tbody>
      </table>
    </div>

    <details style="background: #f8fafc; border: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 14px; font-size: 0.85rem; color: #475569;">
      <summary style="font-weight: 600; cursor: pointer; color: #0f172a;">📜 展开射频模块认证策略与成本预估 (Planning Reference)</summary>
      <div style="margin-top: 8px; line-height: 1.5;">
        <ul>
          <li><b>RED 模块化认证法律现实：</b>与美加 FCC/ISED 的 Modular Approval（模块级授权转移）不同，欧洲 CE/RED 指令<b>不存在所谓的模块直接豁免</b>。即便采购了预认证射频模块，整机厂仍必须执行整机 EMC（EN 301 489）、电气安全（EN 62368-1）以及射频杂散测试，模块认证报告仅能作为符合性评估的技术支持证据。</li>
          <li><b>美加认证成本对比（规划级参考，来自认证实验室技术博客）：</b>
            <ul>
              <li>采用预认证模块（FCC ID / ISED 转移评估）：整机认证费用约 5,000–15,000 美元，周期约 3–5 周。</li>
              <li>板载射频天线自研（Full Modular / Standalone Certification）：整机认证费用约 25,000–75,000 美元以上，周期需 8–14 周以上。</li>
            </ul>
          </li>
          <li><b>合作方生态：</b>主流方案通常对接权威无线认证实验室、第三方软件测评机构及芯片原厂认证协议栈。</li>
        </ul>
      </div>
    </details>
  </section>

</div>


<div class="step-nav-footer" style="display: flex; justify-content: flex-start; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/zh/#engineering-start" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 返回研发流程</a>
</div>
