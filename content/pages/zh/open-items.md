---
title: "待核对条目与实测工程清单 (Open Items & Field Verification List)"
description: "GlobalLockSummary 全球机械门锁开放知识库待核对事项汇总：如实列出四类待办事项（可网上核对、需购买标准正文、需现场实测、需厂商确认），阐明补全方法与协同指引。"
slug: "open-items.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/design-guide" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回工程师设计要点 (Design Guide)
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">AUDIT-LOG · CC BY 4.0</span>
</div>

<div class="step-nav-header" style="background: #0f172a; color: #ffffff; padding: 8px 16px; border-radius: 6px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; font-size: 0.82rem;">
  <span style="font-weight: 700; color: #38bdf8;">第 6 步 / 共 7 步 (研发闭环流程)</span>
  <a href="/zh/site-map" style="color: #cbd5e1; text-decoration: underline;">查看全站 7 步地图 →</a>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #f59e0b; text-transform: uppercase; margin-bottom: 10px;">
    Engineering Transparency · 严谨留白
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">待核对条目与实测工程清单</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    一个坦诚标明知识边界的数据库，远比伪装完备的资料更有工程价值。本页如实说明：<b>全站目前共有 18 项待核实测事项未完全解决</b>。按照处理成本与动作划分为四类，并附有补全路径。
  </p>
</div>

<!-- 顶部数量指标卡 -->
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 14px; margin-bottom: 28px;">
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px; text-align: center;">
    <div style="font-size: 1.6rem; font-weight: 800; color: #0284c7;">5</div>
    <div style="font-size: 0.82rem; font-weight: 600; color: #64748b;">1. 可网上公开查册核对</div>
  </div>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px; text-align: center;">
    <div style="font-size: 1.6rem; font-weight: 800; color: #d97706;">4</div>
    <div style="font-size: 0.82rem; font-weight: 600; color: #64748b;">2. 需付费购买标准正文</div>
  </div>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px; text-align: center;">
    <div style="font-size: 1.6rem; font-weight: 800; color: #dc2626;">6</div>
    <div style="font-size: 0.82rem; font-weight: 600; color: #64748b;">3. 必须现场工规量具实测</div>
  </div>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px; text-align: center;">
    <div style="font-size: 1.6rem; font-weight: 800; color: #475569;">3</div>
    <div style="font-size: 0.82rem; font-weight: 600; color: #64748b;">4. 需锁厂官方图纸确认</div>
  </div>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  【本页重点】：实录全站尚待实验室验证与现场测定的开放线索，推动后装智能锁工程参数持续严谨闭环。
</div>

<h2 id="open-items-table">待核事项四类细分表</h2>

<div style="overflow-x: auto; margin-bottom: 24px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.84rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #0f172a; color: #ffffff;">
        <th style="padding: 10px 12px; border: 1px solid #334155; width: 140px;">事项分类</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">待核参数与背景</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">当前临时口径</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">怎么补全</th>
        <th style="padding: 10px 12px; border: 1px solid #334155; width: 120px;">谁能协助</th>
      </tr>
    </thead>
    <tbody>
      <!-- 类别 1: 可网上公开核对 -->
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0284c7;">1. 可网上查册</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">英国零售多点联动锁常见 92 mm PZ 中心距与 35/45mm 背距分布</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">标“二手参考”，明确说明非国家强制标准</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">检索 ERA、Yale D塞、Fullex 原厂官方工程样本 PDF</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">开源贡献者</td>
      </tr>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #0284c7;">1. 可网上查册</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">UK-02、UK-03、UK-04 英国传统锁具官方规格与原厂手册链接</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">标“待核”</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">在 Yale UK、Union 官网检索对应型号历史归档文档</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">英国锁匠协会会员</td>
      </tr>
      <!-- 类别 2: 需付费购买标准正文 -->
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #d97706;">2. 需购买标准</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">EN 12209 附录 B 机械锁具整机额定操作扭矩极限指标</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">采用 EN 1303 锁芯 1.5 N·m 对应值，标“需对照正文”</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">通过 BSI 或 DIN 官方购买 EN 12209:2016 完整标准正文复核</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">企业合规部门</td>
      </tr>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #d97706;">2. 需购买标准</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">PAS 24:2022 英国多点锁机械总成静载荷与动态撞击合格阈值</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">标“官方资料 (二级)”</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">核对 BSI PAS 24 最新版第 4 节受力指标表</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">检测实验室</td>
      </tr>
      <!-- 类别 3: 必须现场工规量具实测 -->
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #dc2626;">3. 需现场实测</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">门框扣盒口袋避空深度 (Strike Pocket Depth) 统计学分布</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">标“未获取 (需实测)”，给出 ≥20mm 基准建议</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">使用工规深度游标卡尺测量 100 扇欧洲不同年份木门并回传</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">一线安装工程师</td>
      </tr>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #dc2626;">3. 需现场实测</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">老旧受潮木门下沉卡阻工况下的最大钥匙转动阻尼力矩</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">标“未获取 (需实测)”，暂估上限 2.5~3.5 N·m</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">采用数字式扭力扳手在冬夏季老门现场实测记录峰值</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">现场维修锁匠</td>
      </tr>
      <!-- 类别 4: 需厂商官方确认 -->
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 700; color: #475569;">4. 需厂商确认</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">瑞士 RZ 22mm 圆柱锁芯专用内转接套公差配合范围</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">标“二手参考”，参考 Tedee 2022 横评</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">联系 dormakaba 或 KESO 瑞士五金工程支持确认官方图纸</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">品牌原厂工程师</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">如何提交核对数据？</h3>
  <p style="font-size: 0.88rem; color: #475569; line-height: 1.6; margin-bottom: 12px;">
    若您拥有上述缺失的标准正文、测量卡尺数据或原厂技术手册，欢迎点击下方反馈组件直接提交（支持免注册匿名回传或留下您的署名）。核实后将在下一版本更新并公开致谢。
  </p>
  <a href="#feedback" style="display: inline-block; padding: 8px 16px; background: #0f172a; color: #fff; text-decoration: none; border-radius: 4px; font-size: 0.84rem; font-weight: 600;">
    直达页面底部反馈组件 ↓
  </a>
</div>


<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/zh/drive-protection" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 上一步</a>
  <span></span>
</div>
