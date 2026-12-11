---
title: "后装智能锁关键物理尺寸工程速查基准表 (Dimension Reference)"
description: "智能锁后装改装关键物理尺寸基准查询手册：区分标准已固定的查表尺寸与随门变化的必测尺寸，涵盖欧标圆柱锁芯、插芯锁体（PZ）、多点锁齿轮盒、非欧标锁芯及扣盒门缝基准（附工程参数及标注示意图）。"
slug: "dimension-reference.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回工程师设计要点 (Design Guide)
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">DIMENSION-BENCHMARK · CC BY 4.0</span>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  【本页重点】：掌握锁芯外凸量、背距与门缝间隙三大核心安装包络公差，防止内旋钮打到门框或执手干涉。
</div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">第 2 步 / 共 7 步 (研发闭环流程)</span>
  <a href="/zh/site-map" style="color: #cbd5e1; text-decoration: underline;">查看全站 7 步地图 →</a>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Hardware Engineering Answers · 尺寸答案速查
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">后装智能锁关键物理尺寸工程速查表</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    后装智能锁设计时，<b>并非所有尺寸都必须现场拿卡尺逐一测量</b>。工业标准已经完全固定的几何尺寸直接查表即可；只有随门扇厚度、锁体深浅变化的变量才必须现场核准。本页为硬件工程师提供确定性的工程基准。测量方法详见 <a href="/zh/measure" style="color: #38bdf8; text-decoration: underline;">测量向导 (How to Measure) →</a>。
  </p>
</div>

<!-- 顶部必须现场实测清单 -->
<div style="background: #fffbeb; border: 1.5px solid #f59e0b; border-radius: 8px; padding: 18px 20px; margin-bottom: 28px;">
  <h2 style="margin: 0 0 10px; font-size: 1.1rem; color: #92400e; font-weight: 700;">
    ⚠️ 硬件工程师“必须现场实测”清单 (不可仅凭查表)
  </h2>
  <ul style="margin: 0; padding-left: 20px; font-size: 0.88rem; color: #78350f; line-height: 1.7;">
    <li><b>锁芯内/外侧半长 (A / B)：</b>随门扇实际厚度及内外饰板突出量变化，必须从锁体侧面固定螺栓孔中心分别量到内端和外端（如 30/30、35/45 mm）。</li>
    <li><b>实际安装背距 (Backset / Dornmaß)：</b>常见虽有 55/60/65 mm 等档位，但老木门或窄边框门存在 35/40/45 mm 特殊档位，背距小于 40 mm 时电机存在碰擦门框风险，工程上建议实测确认。</li>
    <li><b>门扇净厚度与内外装饰把手面板凸起：</b>直接决定后装电机夹持螺丝长度与旋钮拨片套筒轴向伸出量。</li>
    <li><b>门框扣盒口袋避空深度 (Strike Pocket Depth)：</b>目前行业缺乏公开统一定义，木屑积存或深度不足将导致方舌顶底假锁死，必须现场用深度尺实测。</li>
    <li><b>门扇与门框闭合净间隙 (Door Gap)：</b>下沉门或密封胶条硬化会导致锁舌擦框，实测间隙需保证在 2.5–4.5 mm 内。</li>
    <li><b>无任何钢印刻字的非标锁具：</b>遇到铭牌缺失的杂牌锁，必须全套拆解实测，不得盲目套用任何标准。</li>
  </ul>
</div>

<!-- 分块 1：欧标圆柱锁芯 -->
<h2 id="euro-cylinder">1. 欧标槽型圆柱锁芯尺寸基准 (Euro Profile Cylinder)</h2>
<p style="font-size: 0.88rem; color: #475569; margin-bottom: 12px;">
  依据 DIN 18252 及 EN 1303 标准定义，水滴型锁芯主体轮廓全球高度统一，但半长随门而异。
</p>

<!-- SVG 标注图 1: 锁芯 A/B 标注示意 -->
<div style="text-align: center; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px; margin-bottom: 16px;">
  <svg viewBox="0 0 600 200" style="max-width: 100%; height: auto;" xmlns="http://www.w3.org/2000/svg">
    <title>欧标锁芯 A/B 半长工程标注示意图</title>
    <desc>展示固定螺钉中心线两侧的 A 半长与 B 半长尺寸标注，附示例值 35/35 mm</desc>
    <!-- 锁芯水滴主体 -->
    <rect x="150" y="50" width="300" height="70" rx="10" fill="#f1f5f9" stroke="#334155" stroke-width="2"/>
    <!-- 凸轮槽 -->
    <rect x="285" y="45" width="30" height="80" fill="#cbd5e1" stroke="#334155" stroke-width="1.5"/>
    <!-- M5 固定螺钉孔 -->
    <circle cx="300" cy="100" r="6" fill="#0f172a"/>
    <!-- 中心对称线 -->
    <line x1="300" y1="20" x2="300" y2="170" stroke="#dc2626" stroke-width="1.5" stroke-dasharray="4"/>
    <!-- 尺寸线 A -->
    <line x1="150" y1="35" x2="295" y2="35" stroke="#0284c7" stroke-width="2"/>
    <line x1="150" y1="25" x2="150" y2="45" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="295" y1="25" x2="295" y2="45" stroke="#0284c7" stroke-width="1.5"/>
    <text x="210" y="30" font-family="sans-serif" font-size="12" font-weight="700" fill="#0284c7">A 半长 (示例 35mm)</text>
    <!-- 尺寸线 B -->
    <line x1="305" y1="35" x2="450" y2="35" stroke="#0284c7" stroke-width="2"/>
    <line x1="305" y1="25" x2="305" y2="45" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="450" y1="25" x2="450" y2="45" stroke="#0284c7" stroke-width="1.5"/>
    <text x="360" y="30" font-family="sans-serif" font-size="12" font-weight="700" fill="#0284c7">B 半长 (示例 35mm)</text>
    <!-- 底部水滴外形标注 -->
    <text x="300" y="160" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#475569">固定螺栓孔 (中心基准) · 截面宽 17mm · 高 33mm · 示例 35/35mm 仅供标注参考，非推荐选型</text>
  </svg>
</div>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">参数名称</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">主流工程数值或区间</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">是否随门变化</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工程处置要求</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">数据可信度</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">权威标准与出处</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">详情与来源</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">截面轮廓 (水滴型)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">高 33 mm · 顶宽 17 mm · 腰宽 10 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">否 (全球固定)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">直接查表即可</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 A（标准原文）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18252 / EN 1303</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/zh/sources/src-din-18252" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">DIN 18252 来源卡 ↗</a></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">锁芯半长 (A / B)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">最小 27.5 mm，30 mm 起每 5 mm 一档；常见总长 60–95 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">是 (必须逐门测量)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">必须现场测量</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 B（需对照正文）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18252 档位规范</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/zh/measure#3-锁芯长度" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">怎么量半长 ↗</a></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">内侧凸出净高 (Clamp Height)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">金属夹持需 ≥ 3.0 mm；贴装平贴需 ≤ 1.0 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">是 (取决于门扇厚度)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">必须现场测量</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 B（厂商规格）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Nuki 安装工程白皮书</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/zh/sources/src-nuki-spec" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Nuki 来源卡 ↗</a></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">内旋钮直径与外凸</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">旋钮外径 Ø 28–34 mm · 外凸高 18–28 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">是 (随锁芯品牌而异)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">必须测量或试装套筒</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 B（厂商横评）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">Tedee 2022 横向评测</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/zh/tedee-2022-smart-locks-compared" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Tedee 矩阵 ↗</a></td>
      </tr>
    </tbody>
  </table>
</div>

<!-- 分块 2：欧标插芯锁体 -->
<h2 id="euro-mortise">2. 欧标插芯锁体尺寸基准 (DIN 18251 Mortise Case)</h2>
<p style="font-size: 0.88rem; color: #475569; margin-bottom: 12px;">
  欧标插芯锁体内置于门槽内，由方轴与水滴孔驱动。
</p>

<!-- SVG 标注图 2: 插芯锁体背距、PZ 与面板标注 -->
<div style="text-align: center; background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 20px; margin-bottom: 16px;">
  <svg viewBox="0 0 600 220" style="max-width: 100%; height: auto;" xmlns="http://www.w3.org/2000/svg">
    <title>欧标插芯锁体背距、中心距 PZ 与面板宽度工程标注</title>
    <desc>展示方轴、水滴孔中心距 72mm、背距 55mm 以及面板宽度的尺寸界线</desc>
    <!-- 锁体外框 -->
    <rect x="200" y="30" width="160" height="150" fill="#f8fafc" stroke="#334155" stroke-width="2"/>
    <!-- 门边金属面板 Faceplate -->
    <rect x="180" y="15" width="20" height="180" fill="#94a3b8" stroke="#0f172a" stroke-width="2"/>
    <text x="170" y="105" text-anchor="middle" transform="rotate(-90 170 105)" font-family="sans-serif" font-size="11" font-weight="700" fill="#0f172a">面板宽 20/24mm</text>
    <!-- 方轴孔 8mm -->
    <rect x="251" y="55" width="16" height="16" fill="#0f172a"/>
    <text x="275" y="68" font-family="sans-serif" font-size="11" fill="#334155">方轴 8x8mm</text>
    <!-- 锁芯水滴孔 -->
    <circle cx="259" cy="135" r="8" fill="#0f172a"/>
    <!-- 背距尺寸线 Backset -->
    <line x1="200" y1="45" x2="259" y2="45" stroke="#0284c7" stroke-width="2"/>
    <line x1="200" y1="35" x2="200" y2="55" stroke="#0284c7" stroke-width="1.5"/>
    <line x1="259" y1="35" x2="259" y2="55" stroke="#0284c7" stroke-width="1.5"/>
    <text x="210" y="40" font-family="sans-serif" font-size="11" font-weight="700" fill="#0284c7">背距 55mm</text>
    <!-- 中心距尺寸线 PZ -->
    <line x1="240" y1="63" x2="240" y2="135" stroke="#dc2626" stroke-width="2"/>
    <line x1="230" y1="63" x2="250" y2="63" stroke="#dc2626" stroke-width="1.5"/>
    <line x1="230" y1="135" x2="250" y2="135" stroke="#dc2626" stroke-width="1.5"/>
    <text x="185" y="105" font-family="sans-serif" font-size="11" font-weight="700" fill="#dc2626">PZ 72mm</text>
    <!-- 说明文字 -->
    <text x="420" y="80" font-family="sans-serif" font-size="12" fill="#334155">经典入户木门配置：</text>
    <text x="420" y="102" font-family="sans-serif" font-size="11" fill="#64748b">• 方轴中心到水滴中心 PZ: 72mm</text>
    <text x="420" y="122" font-family="sans-serif" font-size="11" fill="#64748b">• 常见背距 Dornmaß: 55/65mm</text>
    <text x="420" y="142" font-family="sans-serif" font-size="11" fill="#64748b">• 面板长约 235mm (需对照零售件)</text>
  </svg>
</div>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">参数名称</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">主流工程数值或区间</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">是否随门变化</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工程处置要求</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">数据可信度</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">数据来源</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">方轴孔边长 (Spindle)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">8.0 × 8.0 mm（入户门主标）；法标有 7mm，商用 9mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">否 (大区标准固定)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">直接查表 (备变径套)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 B（需对照正文）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18251 锁体标准</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">中心距 (Entfernung / PZ)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">常见 72 mm（室内与常规门）；防盗门有 92 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">否 (标准档位固定)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">看铭牌或简单核尺</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 C（零售规格整理）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">欧洲零售锁体与厂商指南</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">背距 (Dornmaß / Backset)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">常见 55、60、65、80 mm；型材窄门 35/40/45 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">是 (必须逐门核实)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">必须现场测量</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 B（需对照正文）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18251 锁体系列</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">侧面金属面板宽与长</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">宽度 20、22、24 mm 常见；长度约 235 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">否 (分档选配)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">查表核验即可</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 C（零售规格整理）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">欧洲零售市场五金规格</td>
      </tr>
    </tbody>
  </table>
</div>

<!-- 分块 3：多点联动锁 -->
<h2 id="multipoint">3. 多点联动锁齿轮盒与中心距 (Multipoint Gearbox)</h2>
<p style="font-size: 0.88rem; color: #475569; margin-bottom: 12px;">
  多点联动锁在英国与欧洲复合门上极其普及，齿轮盒具有独特的 PZ 尺寸分布。
</p>
<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">参数名称</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">主流工程数值或区间</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">是否随门变化</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工程处置要求</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">数据可信度</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">说明与出处</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">英国常见多点 PZ 中心距</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">零售主流为 92 mm；双方轴有 92/62 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">否 (市场常见规格)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">标 C 级，现场需实测</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 C（市场规格/需实测）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">英国零售市场多点齿轮箱规格（非英标国家强制）</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">英国多点锁齿轮盒背距</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">常见 35 mm 或 45 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">是 (型材深度不同)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">必须现场测量</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 C（市场规格/需实测）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">ERA / Yale / Fullex 零售齿轮箱参数</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">把手固定螺钉孔距</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">常见 205 mm 或 215 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">否 (两种主流选型)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">查验把手型号即可</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 B（需对照正文）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">TS 007 把手配合规范</td>
      </tr>
    </tbody>
  </table>
</div>

<!-- 分块 4：非欧标圆柱体 -->
<h2 id="non-euro">4. 非欧标锁芯尺寸基准 (北欧椭圆 / 瑞士圆柱 / 英国椭圆)</h2>
<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">锁型体系</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">主体几何截面</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">固定定位方式</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工程处置要求</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">数据可信度</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">权威出处</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">北欧椭圆锁芯 (ASSA 体系)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">长轴约 30 mm 扁椭圆</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">顶部双螺栓贯穿门扇由内侧固定底板</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">直接查表备专用转接盘</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 B（需对照正文）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/zh/sources/src-ss-312" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Sold Secure SS 312 ↗</a></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">瑞士圆柱锁芯 (RZ 体系)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">外径 Ø 22 mm 圆柱形带下定位凸肋</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">侧面紧定螺钉固定；瑞士 78mm PZ 锁体</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #166534; font-weight: 600;">直接查表备 22mm 夹套</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 B（厂商图纸）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">ASSA ABLOY 瑞士产品图纸</td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">英国椭圆锁芯 (UK Oval)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">对称扁椭圆，常见总长 70 mm (35/35)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">侧面螺钉，常配装英式多点齿轮盒</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #d97706; font-weight: 600;">总长与 PZ 必须现场实测</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 C（厂商与零售数据）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">英国主流锁匠零售目录</td>
      </tr>
    </tbody>
  </table>
</div>

<!-- 分块 5：扣盒与门框基准 -->
<h2 id="strike-box">5. 扣盒深度与门框配合基准 (Strike Pocket & Door Clearance)</h2>
<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #f1f5f9; color: #0f172a;">
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">配合参数</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">公称定义或基准范围</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">是否随门变化</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">工程处置要求</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">数据可信度</th>
        <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">出处与状态</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">扣盒口袋避空深度 (Pocket Depth)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">方舌完全伸出通常需 ≥ 20–22 mm 避空</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">是 (木工凿槽深浅不一)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 700;">未获取统一定义，必须实测</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309; font-weight: 600;">可信度 E（未获取/需实测）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;"><a href="/zh/sources/src-field-measurement" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">现场实测待核规范 ↗</a></td>
      </tr>
      <tr>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;">门扇与门框闭合净间隙</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">标准要求 2.5–4.5 mm；变形门可能收缩至 <1.5 mm</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">是 (受季节温差与门框下沉影响)</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #dc2626; font-weight: 600;">必须塞尺现场测量</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">可信度 B（需对照正文）</td>
        <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">DIN 18251 工程配合公差</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  相关设计分支：<a href="/zh/measure" style="color: #2563eb; text-decoration: underline;">怎么量量规指导</a> · <a href="/zh/design-guide#branch-2" style="color: #2563eb; text-decoration: underline;">分支 2: 几何尺寸配合与量规</a> · <a href="/zh/retrofit-index" style="color: #2563eb; text-decoration: underline;">改装设计全景索引树</a>
</div>



相关页面：[📊 海外电商代表性防盗机械锁兼容性条目统计 (本库收录)](/zh/bestseller-matrix.html)；[三大统一工程矩阵 (Engineering Matrices: M1, M2, M3)](/zh/engineering-matrices.html)；[📚 出海门锁五金与智能化改造工程词典](/zh/glossary.html)

<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <div style="display: flex; gap: 0.75rem; align-items: center;">
    <a href="/zh/identify" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 上一步</a>
    <a href="/zh/measure" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">相关：现场测量 &rarr;</a>
  </div>
  <a href="/zh/torque-current-estimate" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">下一步: 3. 计算驱动参数 &rarr;</a>
</div>
