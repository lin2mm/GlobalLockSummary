---
title: "后装智能锁改装设计全景索引树 (Retrofit Master Index)"
description: "覆盖智能锁改装设计的 9 大核心主干索引：支持边界、锁型识别、几何量测、扭矩力学、电气动力、门框传感、无线生态与准入合规。"
layout: "default"
lang: "zh"
slug: "retrofit-index.html"
---

<div class="retrofit-tree-wrap" style="max-width: 960px; margin: 0 auto; line-height: 1.6;">
  <div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
    <h2 style="margin: 0 0 8px; font-size: 1.15rem; color: #0f172a; font-weight: 700;">
      🌳 改装设计全景索引导航树 (Retrofit Master Index)
    </h2>
    <p style="margin: 0; font-size: 0.88rem; color: #475569;">
      覆盖智能锁后装工程的 9 大主干分支与 42 个叶子设计节点。分支采用竖线连线展示，叶子节点均打通对应设计详情页与来源文献；新标签页独立浏览。
    </p>
    <div style="display: flex; gap: 12px; align-items: center; margin-top: 14px; flex-wrap: wrap;">
      <button id="copy-tree-btn" type="button" style="padding: 6px 14px; background: #0f172a; color: #fff; border: 1px solid #0f172a; border-radius: 4px; font-size: 0.82rem; font-weight: 600; cursor: pointer;">
        📋 复制纯文本树 (Copy Text Tree)
      </button>
      <a href="/data/retrofit-index.txt" target="_blank" rel="noopener noreferrer" style="font-size: 0.82rem; color: #2563eb; text-decoration: underline;">
        查看纯文本树文件 (/data/retrofit-index.txt) ↗
      </a>
      <span id="copy-tree-status" style="font-size: 0.80rem; font-weight: 600; color: #16a34a;"></span>
    </div>
  </div>

  <style>
    .tree-node-list::before {
      content: "";
      position: absolute;
      top: 0;
      bottom: 12px;
      left: 6px;
      width: 2px;
      background: #cbd5e1;
    }
    .tree-node-item::before {
      content: "";
      position: absolute;
      top: 16px;
      left: 6px;
      width: 12px;
      height: 2px;
      background: #cbd5e1;
    }
  </style>

  <div class="retrofit-tree-hierarchy" style="margin-top: 20px;">
<details class="tree-branch" id="node-0" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 0 范围与边界</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      已核实 (Tier A)
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>核心要点：</b>明确改装可行域，不承诺一把锁适配全部门，逃生门与防火门暂不支持。
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">
        <li class="tree-node-item" id="node-0-0" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-0-0</span>
          <span style="font-weight: 600; color: #0f172a;">竞品调研与代际取舍 (Nuki/Tedee/Danalock/Yale)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/competitors" target="_blank" rel="noopener noreferrer" aria-label="竞品调研与代际取舍 (Nuki/Tedee/Danalock/Yale) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-0-1" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-0-1</span>
          <span style="font-weight: 600; color: #0f172a;">支持与不支持范围</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/design-guide#branch-1" target="_blank" rel="noopener noreferrer" aria-label="支持与不支持范围 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-0-2" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-0-2</span>
          <span style="font-weight: 600; color: #0f172a;">逃生门与防火门 (暂不支持需单独评估)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/design-guide#branch-1" target="_blank" rel="noopener noreferrer" aria-label="逃生门与防火门 (暂不支持需单独评估) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-0-3" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-0-3</span>
          <span style="font-weight: 600; color: #0f172a;">全球锁具多样性与无损约束</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/patent-avoidance" target="_blank" rel="noopener noreferrer" aria-label="全球锁具多样性与无损约束 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
      </ul>
    </div>
  </div>
</details>
<details class="tree-branch" id="node-1" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 1 认锁 (锁型与机构)</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      已核实 (Tier A)
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>核心要点：</b>先认锁芯与锁体机构，区分欧标、北欧、瑞士、英标及多点联动。
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">
        <li class="tree-node-item" id="node-1-1" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-1-1</span>
          <span style="font-weight: 600; color: #0f172a;">锁芯类型 (欧标/北欧/瑞士/英国椭圆)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/euro-locks-overview" target="_blank" rel="noopener noreferrer" aria-label="锁芯类型 (欧标/北欧/瑞士/英国椭圆) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-1-2" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-1-2</span>
          <span style="font-weight: 600; color: #0f172a;">锁体类型 (单点/多点/自动多点/夜闩/5拨杆)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/euro-locks-overview" target="_blank" rel="noopener noreferrer" aria-label="锁体类型 (单点/多点/自动多点/夜闩/5拨杆) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-1-3" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-1-3</span>
          <span style="font-weight: 600; color: #0f172a;">门与场景 (木门/uPVC/铝框/防火门)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/measure" target="_blank" rel="noopener noreferrer" aria-label="门与场景 (木门/uPVC/铝框/防火门) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-1-4" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-1-4</span>
          <span style="font-weight: 600; color: #0f172a;">双向应急功能与转接件</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/adapters" target="_blank" rel="noopener noreferrer" aria-label="双向应急功能与转接件 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
      </ul>
    </div>
  </div>
</details>
<details class="tree-branch" id="node-2" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 2 量 (尺寸与配合)</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      已核实 (Tier B)
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>核心要点：</b>量准 5 个核心尺寸；扣盒深度目前无公开统一定义，需现场实测。
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">
        <li class="tree-node-item" id="node-2-1" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-2-1</span>
          <span style="font-weight: 600; color: #0f172a;">锁芯 A/B 半长</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/dimension-reference#euro-cylinder" target="_blank" rel="noopener noreferrer" aria-label="锁芯 A/B 半长 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-2-2" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-2-2</span>
          <span style="font-weight: 600; color: #0f172a;">旋钮直径与外凸高度</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/dimension-reference#euro-cylinder" target="_blank" rel="noopener noreferrer" aria-label="旋钮直径与外凸高度 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-2-3" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-2-3</span>
          <span style="font-weight: 600; color: #0f172a;">背距与中心距 (英国多点PZ待核实测)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            待核 (Tier E)
          </span>
           <a href="/zh/dimension-reference#multipoint" target="_blank" rel="noopener noreferrer" aria-label="背距与中心距 (英国多点PZ待核实测) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-2-4" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-2-4</span>
          <span style="font-weight: 600; color: #0f172a;">扣盒 (口袋深度未获取实测/锁舌宽)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            未获取 (Tier E)
          </span>
           <a href="/zh/dimension-reference#strike-box" target="_blank" rel="noopener noreferrer" aria-label="扣盒 (口袋深度未获取实测/锁舌宽) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-2-5" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-2-5</span>
          <span style="font-weight: 600; color: #0f172a;">门缝净间隙</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/dimension-reference#strike-box" target="_blank" rel="noopener noreferrer" aria-label="门缝净间隙 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-2-6" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-2-6</span>
          <span style="font-weight: 600; color: #0f172a;">测量模板与数据提交</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/measure" target="_blank" rel="noopener noreferrer" aria-label="测量模板与数据提交 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
      </ul>
    </div>
  </div>
</details>
<details class="tree-branch" id="node-3" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 3 力与机械</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      已核实 (Tier B)
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>核心要点：</b>标准与厂商扭矩在 1.2–2.0 N·m；老旧门卡阻未获取，需锁匠四步法排查。
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">
        <li class="tree-node-item" id="node-3-1" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-3-1</span>
          <span style="font-weight: 600; color: #0f172a;">扭矩基准 (EN 12209 摘要 / 厂商标称)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/design-guide#branch-3" target="_blank" rel="noopener noreferrer" aria-label="扭矩基准 (EN 12209 摘要 / 厂商标称) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-3-2" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-3-2</span>
          <span style="font-weight: 600; color: #0f172a;">卡阻与错位诊断 (锁匠四步流程)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier C)
          </span>
           <a href="/zh/design-guide#branch-3" target="_blank" rel="noopener noreferrer" aria-label="卡阻与错位诊断 (锁匠四步流程) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-3-3" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-3-3</span>
          <span style="font-weight: 600; color: #0f172a;">行程、圈数与动作时间 (360°/720°)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier C)
          </span>
           <a href="/zh/tedee-2022-smart-locks-compared" target="_blank" rel="noopener noreferrer" aria-label="行程、圈数与动作时间 (360°/720°) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-3-4" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-3-4</span>
          <span style="font-weight: 600; color: #0f172a;">手动退出与机械应急优先</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/patent-avoidance#clutch-disconnect" target="_blank" rel="noopener noreferrer" aria-label="手动退出与机械应急优先 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-3-5" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-3-5</span>
          <span style="font-weight: 600; color: #0f172a;">多点锁抬把手前置条件</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/design-guide#branch-1" target="_blank" rel="noopener noreferrer" aria-label="多点锁抬把手前置条件 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
      </ul>
    </div>
  </div>
</details>
<details class="tree-branch" id="node-4" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 4 驱动与电气 (工程假设)</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      工程假设 (Tier D)
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>核心要点：</b>基于 1S 供电、35% 效率估算电流速比；Kelvin 采样与末级绝对磁编码器。
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">
        <li class="tree-node-item" id="node-4-1" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-4-1</span>
          <span style="font-weight: 600; color: #0f172a;">电机与减速比估算逻辑</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/design-guide#branch-4" target="_blank" rel="noopener noreferrer" aria-label="电机与减速比估算逻辑 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-4-2" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-4-2</span>
          <span style="font-weight: 600; color: #0f172a;">单节锂电池/干电池供电工况</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/design-guide#branch-4" target="_blank" rel="noopener noreferrer" aria-label="单节锂电池/干电池供电工况 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-4-3" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-4-3</span>
          <span style="font-weight: 600; color: #0f172a;">驱动与硬件锁存过流保护</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/drive-protection#protection-principles" target="_blank" rel="noopener noreferrer" aria-label="驱动与硬件锁存过流保护 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-4-4" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-4-4</span>
          <span style="font-weight: 600; color: #0f172a;">Kelvin 电流采样与带载电压监测</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/design-guide#branch-4" target="_blank" rel="noopener noreferrer" aria-label="Kelvin 电流采样与带载电压监测 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-4-5" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-4-5</span>
          <span style="font-weight: 600; color: #0f172a;">末级输出轴绝对磁编码器</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/design-guide#branch-4" target="_blank" rel="noopener noreferrer" aria-label="末级输出轴绝对磁编码器 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-4-6" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-4-6</span>
          <span style="font-weight: 600; color: #0f172a;">功耗预算与续航估算</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/frame-module#power-budget" target="_blank" rel="noopener noreferrer" aria-label="功耗预算与续航估算 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
      </ul>
    </div>
  </div>
</details>
<details class="tree-branch" id="node-5" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 5 状态感知与门框模块</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      工程假设 (Tier D)
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>核心要点：</b>区分关门与上锁，真值表融合感知，离线时只报未验证。
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">
        <li class="tree-node-item" id="node-5-1" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-5-1</span>
          <span style="font-weight: 600; color: #0f172a;">四维状态真值表 (轴位/门位/入扣/抬把手)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/state-sensing#truth-table" target="_blank" rel="noopener noreferrer" aria-label="四维状态真值表 (轴位/门位/入扣/抬把手) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-5-2" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-5-2</span>
          <span style="font-weight: 600; color: #0f172a;">入扣传感方案对比 (微动/探针/压力/电感)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/state-sensing#sensor-comparison" target="_blank" rel="noopener noreferrer" aria-label="入扣传感方案对比 (微动/探针/压力/电感) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-5-3" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-5-3</span>
          <span style="font-weight: 600; color: #0f172a;">薄膜 FPC 尾巴与门缝应力验证计划</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            待核 (Tier D)
          </span>
           <a href="/zh/state-sensing#fpc-validation-plan" target="_blank" rel="noopener noreferrer" aria-label="薄膜 FPC 尾巴与门缝应力验证计划 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-5-4" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-5-4</span>
          <span style="font-weight: 600; color: #0f172a;">门框模块供电与微瓦功耗方法</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/frame-module#power-budget" target="_blank" rel="noopener noreferrer" aria-label="门框模块供电与微瓦功耗方法 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-5-5" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-5-5</span>
          <span style="font-weight: 600; color: #0f172a;">离线时报推断锁定或未验证</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/field-issues#fl-04" target="_blank" rel="noopener noreferrer" aria-label="离线时报推断锁定或未验证 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
      </ul>
    </div>
  </div>
</details>
<details class="tree-branch" id="node-6" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 6 无线与软件生态</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      已核实 (Tier B)
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>核心要点：</b>门锁与门框握手，Matter-over-Thread 前置条件，有界自学习。
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">
        <li class="tree-node-item" id="node-6-1" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-6-1</span>
          <span style="font-weight: 600; color: #0f172a;">门锁与门框模块近场无线握手</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/frame-module#wireless-handshake" target="_blank" rel="noopener noreferrer" aria-label="门锁与门框模块近场无线握手 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-6-2" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-6-2</span>
          <span style="font-weight: 600; color: #0f172a;">BLE, Thread, Matter 准入路径</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/design-guide#branch-5" target="_blank" rel="noopener noreferrer" aria-label="BLE, Thread, Matter 准入路径 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-6-3" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-6-3</span>
          <span style="font-weight: 600; color: #0f172a;">相邻五金领域加装改造跨界调研</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/adjacent-products" target="_blank" rel="noopener noreferrer" aria-label="相邻五金领域加装改造跨界调研 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-6-4" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-6-4</span>
          <span style="font-weight: 600; color: #0f172a;">OTA 固件与有界自学习防堵转</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier B)
          </span>
           <a href="/zh/design-guide#branch-4" target="_blank" rel="noopener noreferrer" aria-label="OTA 固件与有界自学习防堵转 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
      </ul>
    </div>
  </div>
</details>
<details class="tree-branch" id="node-7" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 7 安全与市场合规</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      已核实 (Tier A)
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>核心要点：</b>RED 网络安全强制，CRA 法案落地，2027 电池可更换法规。
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">
        <li class="tree-node-item" id="node-7-1" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-7-1</span>
          <span style="font-weight: 600; color: #0f172a;">RED + EN 18031 网络安全强制</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/design-guide#branch-5" target="_blank" rel="noopener noreferrer" aria-label="RED + EN 18031 网络安全强制 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-7-2" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-7-2</span>
          <span style="font-weight: 600; color: #0f172a;">欧盟 CRA 网络韧性法案 I 类</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/design-guide#branch-5" target="_blank" rel="noopener noreferrer" aria-label="欧盟 CRA 网络韧性法案 I 类 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-7-3" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-7-3</span>
          <span style="font-weight: 600; color: #0f172a;">电池法规与运输 (UN 38.3 / 可更换)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/design-guide#branch-5" target="_blank" rel="noopener noreferrer" aria-label="电池法规与运输 (UN 38.3 / 可更换) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-7-4" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-7-4</span>
          <span style="font-weight: 600; color: #0f172a;">EN 12209 / EN 16867 防火逃生</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/euro-locks-overview#safety-alert" target="_blank" rel="noopener noreferrer" aria-label="EN 12209 / EN 16867 防火逃生 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-7-5" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-7-5</span>
          <span style="font-weight: 600; color: #0f172a;">隐私保护与无泄密安全准则</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/sources-confidence" target="_blank" rel="noopener noreferrer" aria-label="隐私保护与无泄密安全准则 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
      </ul>
    </div>
  </div>
</details>
<details class="tree-branch" id="node-8" open style="margin-bottom: 16px; border: 1px solid #cbd5e1; border-radius: 8px; background: #ffffff; overflow: hidden;">
  <summary style="padding: 12px 16px; background: #f8fafc; font-weight: 700; font-size: 1.05rem; color: #0f172a; cursor: pointer; display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #e2e8f0;">
    <span>🌳 8 验证与数据</span>
    <span style="font-size: 0.75rem; font-weight: 600; padding: 2px 8px; border-radius: 4px; background: #0284c715; color: #0284c7; border: 1px solid #0284c740;">
      已核实 (Tier A)
    </span>
  </summary>
  <div style="padding: 14px 18px;">
    <p style="margin: 0 0 12px; font-size: 0.86rem; color: #475569;">
      <b>核心要点：</b>测试清单，可信度分级体系，待核条目与数据提交。
    </p>
    <div style="overflow-x: auto;">
      <ul class="tree-node-list" style="list-style: none; padding-left: 20px; margin: 0; position: relative;">
        <li class="tree-node-item" id="node-8-1" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-8-1</span>
          <span style="font-weight: 600; color: #0f172a;">台架保护原则与验证清单 (TI DRV8213)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            工程假设 (Tier D)
          </span>
           <a href="/zh/drive-protection#bench-candidate" target="_blank" rel="noopener noreferrer" aria-label="台架保护原则与验证清单 (TI DRV8213) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-8-2" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-8-2</span>
          <span style="font-weight: 600; color: #0f172a;">数据来源与可信度分级体系</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/sources-confidence" target="_blank" rel="noopener noreferrer" aria-label="数据来源与可信度分级体系 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-8-3" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-8-3</span>
          <span style="font-weight: 600; color: #0f172a;">待核条目清单 (现场需复核)</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="/zh/sources-confidence#pages-status-summary" target="_blank" rel="noopener noreferrer" aria-label="待核条目清单 (现场需复核) (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
        <li class="tree-node-item" id="node-8-4" style="position: relative; padding: 6px 0 6px 20px; font-size: 0.88rem; color: #334155; line-height: 1.5;">
          <span style="font-family: ui-monospace, monospace; font-size: 0.78rem; font-weight: 700; color: #64748b; margin-right: 6px;">node-8-4</span>
          <span style="font-weight: 600; color: #0f172a;">提交需求与纠错数据</span>
          <span style="display: inline-block; font-size: 0.70rem; font-weight: 600; padding: 1px 6px; border-radius: 3px; background: #f1f5f9; color: #475569; border: 1px solid #cbd5e1; margin-left: 6px;">
            已核实 (Tier A)
          </span>
           <a href="#feedback" target="_blank" rel="noopener noreferrer" aria-label="提交需求与纠错数据 (在新标签页打开)" style="color: #2563eb; font-weight: 600; text-decoration: underline; margin-left: 8px; font-size: 0.80rem;">详情 ↗</a>
        </li>
      </ul>
    </div>
  </div>
</details></div>
</div>

<script>
  (function() {
    var btn = document.getElementById('copy-tree-btn');
    var status = document.getElementById('copy-tree-status');
    if (btn) {
      btn.addEventListener('click', function() {
        fetch('/data/retrofit-index.txt')
          .then(function(r) { return r.text(); })
          .then(function(txt) {
            navigator.clipboard.writeText(txt).then(function() {
              if (status) {
                status.textContent = '已复制纯文本树！';
                setTimeout(function() { status.textContent = ''; }, 3000);
              }
            });
          })
          .catch(function() {
            window.open('/data/retrofit-index.txt', '_blank');
          });
      });
    }
  })();
</script>
