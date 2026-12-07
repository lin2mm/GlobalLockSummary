---
title: "数据来源规范与可信度分级体系"
description: "GlobalLockSummary 全球机械门锁开放知识库的数据来源溯源标准、5 级可信度分级体系（A/B/C/D/E）与各页面数据可信度状态汇总。"
layout: "default"
lang: "zh"
---

<div class="sources-confidence-container" style="max-width: 960px; margin: 0 auto; line-height: 1.6; color: #1e293b;">

  <div class="hero-summary" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
    <h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">📐 全球机械门锁数据来源与可信度分级规范</h2>
    <p style="margin: 0; font-size: 0.90rem; color: #334155;">
      本站所有机械尺寸、扭矩指标与后装工程假设均实行严格的<b>“无来源不写、不凭记忆估算”</b>铁律。为了让研发工程师与机构设计人员清晰区分“可直接开模”与“仅供估算”的参数，本站设立 5 级（A/B/C/D/E）数据置信度分级体系。
    </p>
  </div>

  <!-- 分级定义表 -->
  <section id="tier-definitions" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      1. 可信度 5 级分级标准与工程用途界限
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      <b>核心结论：</b>A 级可直接用于数控开模与安规审核；B 级适用于公称配合；C/D 级仅用于方案论证与初步功率选型；E 级严禁作为设计依据，必须在现场取得实测样板。
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1; width: 14%;">级别 / 标识</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1; width: 22%;">来源类型与定义</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1; width: 32%;">能用来做什么 (Allowed Uses)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1; width: 32%;">不能用来做什么 (Prohibited Uses)</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #15803d;">A 级 · 官方标准</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">国家/行业标准正文（如 DIN 18252, EN 1303, EN 12209）</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">作为五金开模、公差带设定、安规测试及法律合规的唯一基准。</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c;">不能代表老旧门扇变形下垂或施工不良导致的实际变异。</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #0284c7;">B 级 · 厂商规范</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">主流锁厂原厂技术手册、CAD 图纸或产品规格书（如 SimonsVoss, ASSA ABLOY, Tedee）</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">用于匹配特定品牌型号的转接件、尾轴法兰与额定电机扭矩。</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c;">不能作为其他未经实测同类竞品锁芯的通用开模尺寸。</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #ca8a04;">C 级 · 评测与文献</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">公开技术博客、第三方拆解横测、锁匠行业实测报告</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">用于工程方案预研、竞品扭矩与结构横向对比、常见失效模式分析。</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c;">不能作为精密机械配合依据，不排除厂商宣传口径或测试误差。</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #d97706;">D 级 · 工程假设</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">基于理论力学公式推导、动力学假设（如 1S 供电、η=35%、10 rpm 电流估算）</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">用于指导电机减速比选型、电池放电倍率预算及初步 PCB 走线。</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c;">严禁代替整机台架低温、跌落及极端卡阻堵转测试。</td>
          </tr>
          <tr style="background: #fffbeb;">
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 700; color: #b45309;">E 级 · 未获取/待核</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">缺乏公开权威文献或存在矛盾的数据（如老旧门卡死扭矩、欧洲门框扣盒深度）</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">仅作为待办事项提示工程师必须在现场使用卡尺或测力计采集数据。</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b91c1c; font-weight: 600;">严禁写入生产规格书，严禁投入开模与量产。</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <!-- 页面数据来源状态汇总 -->
  <section id="pages-status-summary" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      2. 站内各页面数据来源状态汇总
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 14px;">
      本站全量页面对每一个数值均打上了溯源标记。下表汇总了核心页面中各级别数据的分布情况：
    </p>

    <div style="overflow-x: auto; margin-bottom: 14px;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.85rem; text-align: left;">
        <thead>
          <tr style="background: #f1f5f9; color: #0f172a;">
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">核心页面路径</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">主要涵盖锁族/主题</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">A/B 级 (有权威来源)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">C/D 级 (评测与工程假设)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">E 级 (未获取/待核)</th>
            <th style="padding: 8px 10px; border: 1px solid #cbd5e1;">综合置信度</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/zh/euro-locks-overview" style="color: #2563eb;">/zh/euro-locks-overview</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">欧洲 7 大核心锁型及截面对比</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">18 项</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">6 项</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">4 项 (扣盒深、北欧截面等)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #15803d; font-weight: 600;">High (A/B 主导)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/zh/design-guide" style="color: #2563eb;">/zh/design-guide</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">动力学、电路假设与准入清单</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">12 项</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">9 项 (电流速比假设)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">3 项 (老旧门扭矩等)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #0284c7; font-weight: 600;">Moderate (工程参考)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/zh/euro-locks-catalog" style="color: #2563eb;">/zh/euro-locks-catalog</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">22 款欧洲实物图谱与参数</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">14 款实拍</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">0 项</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">8 款暂无实拍待采集</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #15803d; font-weight: 600;">High (实物为准)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/zh/tedee-2022-smart-locks-compared" style="color: #2563eb;">/zh/tedee-2022...</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">4 款主流智能锁横测复原</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">0 项 (非官方标准)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">16 项 (厂商实测与博客)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">1 项 (部分档位待核)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #ca8a04; font-weight: 600;">Category C (文献横评)</td>
          </tr>
          <tr>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; font-weight: 600;"><a href="/zh/locks/nordic-oval-cylinder" style="color: #2563eb;">/zh/locks/nordic...</a></td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">北欧椭圆锁芯体系</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">4 项</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0;">2 项</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #b45309;">2 项 (截面图纸未获取)</td>
            <td style="padding: 8px 10px; border: 1px solid #e2e8f0; color: #854d0e; font-weight: 600;">Needs Review (待核)</td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <!-- 公开来源清单 -->
  <section id="public-sources-list" style="margin-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      3. 公开引用文献与标准正文清单
    </h2>
    <div style="font-size: 0.85rem; color: #475569; line-height: 1.8;">
      <ul>
        <li><b>DIN 18252:2018-05:</b> 门用槽型锁芯 (Profilzylinder für Türschlösser) —— 规定了 17×33 mm 轮廓及固定螺孔公差。</li>
        <li><b>DIN 18251-1 / DIN 18251-2:</b> 门用插芯锁 (Einsteckschlösser) —— 规定了欧标室内门与防盗门背距、方轴孔及面板尺寸。</li>
        <li><b>EN 1303:2015:</b> 建筑五金 - 锁具锁芯 - 要求与测试方法 (Building hardware - Cylinders for locks)。</li>
        <li><b>EN 12209:2016:</b> 机械操作锁具与锁舌装置 (Mechanically operated locks and latches)。</li>
        <li><b>SimonsVoss 3061 Data Sheet:</b> Digital Cylinder 3061 Scandinavian Oval profile specification sheet (2023).</li>
        <li><b>SALTO Systems DLok Technical Catalog:</b> Electronic cylinder installation and escutcheon drawings (2022).</li>
        <li><b>Tedee Engineering Blog (2022-03-17):</b> Smart Lock Comparison: Tedee, Nuki, Danalock, Yale Linus (captured from official blog release).</li>
      </ul>
      <p style="margin-top: 10px; font-size: 0.80rem; color: #64748b;">
        * 本页面更新日期：2026-09-18 UTC。若对数据有纠错或掌握未公开文献，请点击页面底部“工程师直通反馈”提交。
      </p>
    </div>
  </section>

</div>
