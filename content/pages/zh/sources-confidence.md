---
title: "数据来源规范与可信度分级体系"
description: "GlobalLockSummary 全球机械门锁开放知识库的数据来源溯源标准、5 级可信度分级体系（A/B/C/D/E）与各页面数据可信度状态汇总。"
layout: "default"
lang: "zh"
---

<div class="entry-page-intro" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.25rem 1.5rem; margin-bottom: 2rem;">
  <div style="font-size: 0.82rem; font-weight: 700; color: #475569; text-transform: uppercase; margin-bottom: 0.35rem;">数据治理与可信度入口 (DATA CONFIDENCE PORTAL)</div>
  <div class="entry-page-purpose" style="font-size: 1.1rem; font-weight: 800; color: #0B1D47; margin-bottom: 0.75rem;">
    🎯 核心解决问题：如何让研发工程师与机构设计人员清晰分辨哪些数据是已验证的官方标准、哪些仅是工程假设？
  </div>
  <p style="font-size: 0.9rem; color: #334155; line-height: 1.6; margin: 0 0 1rem;">
    本站坚持“无来源不写、不凭记忆估算”。确立四档工程置信度分级体系（官方资料、二手参考、工程假设、未获取），定义每条参数的工程可用边界。
  </p>

  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 1.25rem;">
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">📋 工程师使用数据时需准备与核对的资料</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><strong>官方资料</strong>：对应国家/行业标准代号与版本年份（如 DIN 18251-1:2002）</li>
        <li><strong>工程假设</strong>：传动效率取值（60%~75%）与电池在极限低温（-20℃）工况衰减率</li>
        <li><strong>未获取</strong>：非欧标特殊异形锁芯公差、极端安装门缝必须执行样件自测</li>
      </ul>
    </div>
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">⚖️ 四档置信度使用红线</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><strong>可直接用于机构开模</strong>：仅限绿色【官方资料】且需校验版本号；</li>
        <li><strong>仅供方案论证与选型预估</strong>：蓝色【二手参考】与黄色【工程假设】；</li>
        <li><strong>严禁假设与盲改</strong>：灰色【未获取/待核】及涉及 EN 179/1125 防火逃生红线。</li>
      </ul>
    </div>
  </div>

  <div class="entry-page-nav-actions" style="display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center;">
    <a class="btn btn-primary" href="/zh/dimension-reference.html" style="text-decoration: none;">下一步：查对已标定尺寸基准表 →</a>
    <a class="btn btn-secondary" href="/zh/locks/index.html" style="text-decoration: none;">浏览各锁族数据来源与评级 →</a>
    <a class="btn btn-secondary" href="/zh/site-map.html" style="text-decoration: none;">全站工程地图 →</a>
    <a class="back-home-link" href="/zh/index.html" style="font-size: 0.85rem; color: #64748b; text-decoration: underline; margin-left: auto;">← 返回首页</a>
  </div>
</div>


<div class="sources-confidence-container" style="max-width: 960px; margin: 0 auto; line-height: 1.6; color: #1e293b;">

  <div class="hero-summary" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
    <h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">📐 全球机械门锁数据来源与可信度分级规范</h2>
    <p style="margin: 0; font-size: 0.90rem; color: #334155;">
      本站所有机械尺寸、扭矩指标与后装工程假设均实行严格的<b>“无来源不写、不凭记忆估算”</b>铁律。为了让研发工程师与机构设计人员清晰区分“可直接开模”与“仅供估算”的参数，本站设立 5 级（A/B/C/D/E）数据置信度分级体系。
    </p>
  </div>

  <!-- 分级定义表 -->
  <!-- 分级定义表 (P7 四档可信度设计) -->
  <section id="tier-definitions" style="margin-bottom: 32px; border-bottom: 1px solid #e2e8f0; padding-bottom: 24px;">
    <h2 style="font-size: 1.1rem; color: #0f172a; border-left: 4px solid #2563eb; padding-left: 10px; margin-bottom: 12px;">
      1. 四档工程数据可信度分级体系
    </h2>
    <p style="font-size: 0.88rem; color: #475569; margin-bottom: 16px;">
      前端展示采用四档颜色与文字组合（颜色 + 图标 + 文字），严格满足无障碍对比度要求（≥ 4.5:1）。内部保留 A~E 审计层，页面不展示内部编号。红色仅用于人身安全、紧急逃生与防火风险提示。
    </p>

    <div style="overflow-x: auto;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
        <thead>
          <tr style="background: #0f172a; color: #ffffff;">
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 140px;">可信度等级</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 180px;">定义与数据基础</th>
            <th style="padding: 10px 12px; border: 1px solid #334155;">工程师怎么用</th>
            <th style="padding: 10px 12px; border: 1px solid #334155;">不能怎么用</th>
            <th style="padding: 10px 12px; border: 1px solid #334155; width: 180px;">典型示例</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #166534; background: #f0fdf4;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #16a34a; margin-right: 6px;"></span>🟢 官方资料
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">国家/行业标准正文、一手厂商规格书、官方认证报告</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #166534;">可作为设计输入，但仍要核对具体型号与标准版本号。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">不能忽略区域修正案或不同厂家的公差累积。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">DIN 18252 锁芯截面、EN 1303 扭矩规范</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #854d0e; background: #fefce8;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #ca8a04; margin-right: 6px;"></span>🟡 二手参考
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">第三方技术文章、机构横向评测、行业媒体实测报道</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #854d0e;">先交叉验证至少两家独立来源，用于方案预研。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">不能直接作为开模或受力安全边界的唯一依据。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">Tedee 2022 横评实测扭矩、零售齿轮箱参数</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #1e40af; background: #eff6ff;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #2563eb; margin-right: 6px;"></span>🔵 工程假设
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">理论物理推导公式、电机传动效率模型、工程经验假设</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #1e40af;">只作研发起点，必须在实验台架或现场环境中实测标定。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">不能当作既成事实，切忌直接用于量产固件参数固化。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">动力总成效率 η=35%、四维状态真值表</td>
          </tr>
          <tr>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #475569; background: #f8fafc;">
              <span style="display: inline-block; width: 8px; height: 8px; border: 1.5px dashed #64748b; margin-right: 6px;"></span>⚪ 未获取 (需实测)
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">缺乏公开统一标准，或行业各厂尺寸发散无法查表</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #475569;">不得直接使用，必须到现场拿工规量具采样测量。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">不得凭主观臆想填补数值，不得推测估算。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">扣盒口袋避空深度、受潮老木门下沉卡阻力矩</td>
          </tr>
          <tr style="border-top: 2px solid #ef4444;">
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #b91c1c; background: #fef2f2;">
              <span style="display: inline-block; width: 10px; height: 10px; border-radius: 50%; background: #dc2626; margin-right: 6px;"></span>🔴 安全风险 (铁律警示)
            </td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">EN 179 / EN 1125 紧急逃生、EN 1634 防火密封隔离</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #b91c1c;">需单独评估，任何后装方案不得妨碍单手推压即刻逃生。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0; color: #dc2626;">切忌后装加装电机锁死逃生通道或破坏防火门认证。</td>
            <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">逃生推杠门、防火防烟入户防火门</td>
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

### 全球五金文献与标准出处索引

[src-din-18252](/zh/sources/src-din-18252) · [src-din-18251](/zh/sources/src-din-18251) · [src-en-12209](/zh/sources/src-en-12209) · [src-en-1303](/zh/sources/src-en-1303) · [src-ss-312](/zh/sources/src-ss-312) · [src-en-179-1125](/zh/sources/src-en-179-1125) · [src-nuki-spec](/zh/sources/src-nuki-spec) · [src-tedee-spec](/zh/sources/src-tedee-spec) · [src-tedee-2022](/zh/sources/src-tedee-2022) · [src-current-estimate-formula](/zh/sources/src-current-estimate-formula) · [src-motor-blog-ref](/zh/sources/src-motor-blog-ref) · [src-eu-red-cybersecurity](/zh/sources/src-eu-red-cybersecurity) · [src-eu-cra-regulation](/zh/sources/src-eu-cra-regulation) · [src-eu-battery-regulation](/zh/sources/src-eu-battery-regulation) · [src-iec-62133-un383](/zh/sources/src-iec-62133-un383) · [src-field-measurement](/zh/sources/src-field-measurement) · [src-as-4145-2](/zh/sources/src-as-4145-2) · [src-ti-drv8213](/zh/sources/src-ti-drv8213) · [src-assa-switch-contacts](/zh/sources/src-assa-switch-contacts) · [src-interlink-fsr400](/zh/sources/src-interlink-fsr400) · [src-ti-ldc0851](/zh/sources/src-ti-ldc0851) · [src-omron-d2hw](/zh/sources/src-omron-d2hw) · [src-ttlock-api](/zh/sources/src-ttlock-api) · [src-august-spec](/zh/sources/src-august-spec) · [src-bs-3621](/zh/sources/src-bs-3621) · [src-pas-24](/zh/sources/src-pas-24) · [src-era-catalog](/zh/sources/src-era-catalog) · [src-tedee-2022-comparison](/zh/sources/src-tedee-2022-comparison)

相关页面：[数据质量审计与缺陷纠偏台账](/zh/data-quality.html)；[开放数据与机器可读文件下载](/zh/data.html)；[全球机械门锁工程数据中心与 B2B 资产枢纽](/zh/data-hub.html)；[版权、引用与下架机制说明](/zh/copyright-policy.html)
