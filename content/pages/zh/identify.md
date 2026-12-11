---
title: 识别我的锁 · 现场快速排查向导
description: 面向门锁识别与现场安装人员：通过五问机械特征排查锁定锁型大类，获取关键尺寸量测项与后装兼容性分析指引。
---

<div class="entry-page-intro" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.25rem 1.5rem; margin-bottom: 2rem;">
  <div style="font-size: 0.82rem; font-weight: 700; color: #475569; text-transform: uppercase; margin-bottom: 0.35rem;">门锁识别与安装人员入口 (FIELD PORTAL)</div>
  <div class="entry-page-purpose" style="font-size: 1.1rem; font-weight: 800; color: #0B1D47; margin-bottom: 0.75rem;">
    🎯 核心解决问题：我眼前的这把机械门锁，能不能安装智能锁？
  </div>
  <p style="font-size: 0.9rem; color: #334155; line-height: 1.6; margin: 0 0 1rem;">
    通过物理机械特征交互过滤锁定全球 17 大标准化锁族，提前排查锁舌行程、面板卡阻与门厚空间。
  </p>

  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 1.25rem;">
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">📋 现场拍摄与量测前需准备的资料</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><strong>锁体侧面实拍</strong>：拍摄锁舌（Latch/Deadbolt）伸缩状态及导向板螺丝孔距</li>
        <li><strong>核心几何尺寸</strong>：背距（Backset）、中心距（PZ）、锁芯内外半长及门扇净厚度</li>
        <li><strong>关键五金配合</strong>：门框扣板与扣盒口袋深度、把手回弹阻尼与方轴截面（7/8/9mm）</li>
      </ul>
    </div>
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">⚖️ 数据置信度与功能状态说明</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><span class="badge-planned" style="display: inline-block; font-size: 0.72rem; font-weight: 600; padding: 1px 5px; border-radius: 3px; background: #fef2f2; color: #991b1b; border: 1px solid #fecaca;">规划中·未实现</span> <strong>手机拍照自动识别</strong>仍在模型训练规划中，当前不可用；</li>
        <li><strong>当前可用</strong>：下方的“五问机械特征排查向导”（离线纯前端逻辑，已验证）；</li>
        <li><strong>工程数据支持</strong>：本向导关联 17 大标准锁族基准参数，按官方标准分级标定。</li>
      </ul>
    </div>
  </div>

  <div class="entry-page-nav-actions" style="display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center;">
    <a class="btn btn-primary" href="/zh/measure.html" style="text-decoration: none;">现场流程分支：获取精准量测指南 →</a>
    <a class="btn btn-secondary" href="/zh/dimension-reference.html" style="text-decoration: none;">查阅尺寸基准表 →</a>
    <a class="btn btn-secondary" href="/zh/design-guide.html" style="text-decoration: none;">前往工程设计要点与工程假设指南 →</a>
    <a class="back-home-link" href="/zh/index.html" style="font-size: 0.85rem; color: #64748b; text-decoration: underline; margin-left: auto;">← 返回首页</a>
  </div>
</div>

## 机械特征快速排查向导 (Interactive Lock Identifier)

回答关于眼前这扇门的五个关键物理特征问题。向导会在浏览器本地完成特征权重计算，锁定最匹配的锁族，并输出必须实测的尺寸清单与适用改造架构。

{{wizard}}

> [!TIP] 🇯🇵 日本门锁快速反查（无需任何测量）
> 如果你的门侧面金属面板（フロント）上刻有英文字母（如 **MIWA LA**、**MIWA 13LA**、**GOAL LX** 等），无需使用此问卷，直接进入 [👉 日本主流门锁面板刻印速查字典](japan-engravings.html)，1 秒精准锁定 CAD 开孔图纸与智能锁转接夹具型号！

## 现场人工经验排查顺序 (Field Locksmith Manual Checklist)

如果你更习惯现场人工逐项判断，建议遵循标准工单排查顺序：

1. **钥匙孔与锁芯形态**：插进一个可拆卸锁芯（欧标 DIN 槽型、英标椭圆或北欧椭圆），还是锁体自带钥匙孔？门锁面板上直接开钥匙孔且无独立锁芯，通常属于英式拨杆锁（BS 3621）。
2. **内侧旋钮与控制件**：单圆形旋钮、下压把手、球形把手、防盗拨片，还是高大的推拉式把手？内侧控制件决定了后装驱动电机的转接构件形状。
3. **上锁动作是否需要抬把手**：若需要上抬把手方能伸出多点锁舌，属于多点联动锁（Multipoint Lock），电机必须具备大转角与防卡阻驱动能力。
4. **背距（Backset）测量**：门扇边缘至锁芯回转中心距离。55mm/60mm 常见于欧洲与东南亚；64mm 常见于日本；60mm/70mm（2-3/8" 或 2-3/4"）常见于北美。
5. **中心距（PZ）测量**：方轴中心到锁芯旋转中心距离。72mm 是欧式室内门，92mm 是欧式入户门与多点门，85mm 常见于亚太。

完成初步锁型定位后，请严格对照 [精准量测指南](measure.html) 与 [后装智能锁关键物理尺寸工程速查表](dimension-reference.html) 完成卡尺复核。

> [!NOTE] 拍照尺寸比对辅助
> [拍照量尺寸工具](photo.html) 允许在拍摄时放置标准 ISO/IEC 7810 ID-1 卡片（如标准银行卡 85.60 × 53.98 mm）作为像素比例尺，辅助估算关键几何开孔（离线计算，不上传图像）。

## 向导能力边界与置信度约束

本向导仅作为现场快速排查工具，不能替代卡尺实测。五问向导推导出的结果属于工程概率匹配，需通过实际测量尺寸予以确认或排除；各项锁族数据按 [数据来源规范与可信度分级体系](sources-confidence.html) 执行官方资料核对。

<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/zh/competitors" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 上一步</a>
  <div style="display: flex; gap: 0.75rem; align-items: center;">
    <a href="/zh/measure" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">现场流程分支：获取精准量测指南 &rarr;</a>
    <a href="/zh/dimension-reference" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">下一步: 2. 核对结构与尺寸 (安装包络与公差) &rarr;</a>
  </div>
</div>
