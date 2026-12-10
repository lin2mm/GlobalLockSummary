
<section class="tools-quick-access" style="margin: 2.5rem 0; padding: 1.5rem; background: var(--bg-surface-alt, #f8fafc); border: 1px solid var(--border-subtle, #e2e8f0); border-radius: 8px;">
  <h2 style="font-size: 1.25rem; margin-top: 0; color: #0f172a;">🛠️ 全局工程工具直达 (Engineering Tools)</h2>
  <p style="font-size: 0.9rem; color: #475569; margin-bottom: 1rem;">一键直达核心数据模型、工程图谱、矩阵规范与底层审计台账：</p>
  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem;">
    <a href="/zh/knowledge-map" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">🗺️ 工程知识图谱 (Knowledge Map)</a>
    <a href="/zh/engineering-matrices" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">📊 工程矩阵 M1/M2/M3 (Matrices)</a>
    <a href="/zh/competitors-timeline" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">⏳ 后装锁总览与时间线 (Timeline)</a>
    <a href="/zh/data" style="display: block; padding: 0.75rem 1rem; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; text-decoration: none; color: #1e3a8a; font-weight: 600;">🏛️ 数据中心与质量审计 (Data Hub)</a>
  </div>
</section>


---
title: "开放数据与机器可读文件下载 (Data & Downloads)"
description: "GlobalLockSummary 全球机械门锁开放知识库全量机器可读数据集：提供 JSON、CSV 与纯文本格式文件下载，涵盖锁族几何图鉴、国际门窗五金标准、事实参数卡与后装改装索引树。"
slug: "data.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/index.html" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回知识库首页
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">DATASETS · CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    Machine Readable · 开放数据资产
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">开放数据与机器可读文件下载</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    为支持锁具研发工程师、学术研究人员及 AI 大模型进行本地批量分析与仿真建模，本站所有结构化数据均以标准化机器可读格式发布，并遵循 <b>CC BY 4.0</b> 国际知识共享许可协议开源。
  </p>
</div>

<div class="page-key-takeaway" style="background: #f8fafc; border-left: 4px solid #2563eb; border-radius: 0 6px 6px 0; padding: 12px 16px; margin-bottom: 20px; font-size: 0.9rem; font-weight: 600; color: #1e293b; box-shadow: 0 1px 2px rgba(0,0,0,0.03);">
  【本页重点】：提供全站开源机读 JSON 数据镜像与 CSV 模板下载，支持自动化流水线导入与离线工程评估。
</div>

<h2 id="available-datasets">1. 核心数据集下载清单</h2>

<div style="overflow-x: auto; margin-bottom: 28px;">
  <table style="width: 100%; border-collapse: collapse; font-size: 0.86rem; text-align: left; background: #ffffff; border: 1px solid #cbd5e1;">
    <thead>
      <tr style="background: #0f172a; color: #ffffff;">
        <th style="padding: 10px 12px; border: 1px solid #334155;">数据集名称</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">文件格式</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">内容说明</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">面向受众</th>
        <th style="padding: 10px 12px; border: 1px solid #334155;">直接下载</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">门锁实物样本图鉴 (Catalog)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">JSON / CSV</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">收录全球 75 款门锁实物档案、大区编号、锁族分类、实物照片与工程备注</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">五金采购、外贸选型人员</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">
          <a href="/data/catalog.json" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline; font-weight: 600;">JSON ↗</a> · 
          <a href="/data/catalog.csv" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline; font-weight: 600;">CSV ↗</a>
        </td>
      </tr>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">全球门锁工业标准 (Standards)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">JSON / CSV</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">收录 17 项主要国家与国际标准（DIN、EN、BS、ANSI、AS 等）适用范围与强制性状态</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">合规认证、结构工程师</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">
          <a href="/data/standards.csv" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline; font-weight: 600;">CSV ↗</a>
        </td>
      </tr>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">工程事实与参数卡 (Facts)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">JSON / CSV</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">34 项核心几何公差、电机工况电流估算、扭矩与四维真值表，含四档可信度标注</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">电控动力与固件算法团队</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">
          <a href="/data/facts.csv" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline; font-weight: 600;">CSV ↗</a>
        </td>
      </tr>
      <tr>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0; font-weight: 600;">改装设计全景索引树 (Retrofit Tree)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">TXT (纯文本树)</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">9 大核心主干与 42 个叶子设计节点层次树，带层级竖线与详情超链接</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">产品经理、系统架构师</td>
        <td style="padding: 10px 12px; border: 1px solid #e2e8f0;">
          <a href="/data/retrofit-index.txt" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline; font-weight: 600;">TXT ↗</a>
        </td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="field-definitions">2. 核心字段说明 (人读列名指南)</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <h3 style="margin-top: 0; font-size: 1.05rem; color: #0f172a;">catalog.csv 字段字典</h3>
  <ul style="font-size: 0.88rem; color: #334155; line-height: 1.7; margin-bottom: 0;">
    <li><b>id：</b>大区唯一编号，例如 <code>EU-19</code>、<code>US-01</code>。</li>
    <li><b>familyId：</b>所属锁族标识符，例如 <code>euro-cylinder-mortise</code>（欧标插芯锁族）。</li>
    <li><b>title_zh / title_en：</b>门锁型号的双语标准名称。</li>
    <li><b>region：</b>锁具流行的大区或国家范围。</li>
    <li><b>status：</b>核查状态，<code>verified</code>（已核实）或 <code>needs-review</code>（待核实测）。</li>
  </ul>
</div>

<h2 id="how-to-use">3. 如何在常见工具中打开与分析</h2>

<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 16px; margin-bottom: 24px;">
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px 16px;">
    <h4 style="margin: 0 0 8px; font-size: 0.95rem; color: #0f172a;">在 Microsoft Excel 中使用</h4>
    <p style="margin: 0; font-size: 0.84rem; color: #475569; line-height: 1.5;">
      直接点击上方 CSV 链接下载文件。在 Excel 中依次点击【数据】→【来自文本/CSV】，文件原始编码选择 <b>UTF-8</b>，即可完整保留所有中文字符与几何尺寸数值。
    </p>
  </div>
  <div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 6px; padding: 14px 16px;">
    <h4 style="margin: 0 0 8px; font-size: 0.95rem; color: #0f172a;">在 Python (Pandas) 中使用</h4>
    <p style="margin: 0; font-size: 0.84rem; color: #475569; line-height: 1.5;">
      运行一行代码直接加载网络流：<br/>
      <code style="font-size: 0.78rem; background: #f1f5f9; padding: 2px 4px; border-radius: 3px; display: inline-block; margin-top: 4px;">import pandas as pd<br/>df = pd.read_csv('https://.../data/catalog.csv')</code>
    </p>
  </div>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  相关资源：<a href="/sitemap.xml" style="color: #2563eb; text-decoration: underline;">Sitemap.xml ↗</a> · <a href="/llms.txt" style="color: #2563eb; text-decoration: underline;">llms.txt ↗</a> · <a href="/zh/sources-confidence" style="color: #2563eb; text-decoration: underline;">数据可信度分级体系 ↗</a>
</div>
