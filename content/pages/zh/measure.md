---
title: 测量指南
description: 如何正确测量门锁——背距、中心距、锁芯两段长度、面板、方轴与门厚，以及仍然可用的公差。
---

<div class="entry-page-intro" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.25rem 1.5rem; margin-bottom: 2rem;">
  <div style="font-size: 0.82rem; font-weight: 700; color: #475569; text-transform: uppercase; margin-bottom: 0.35rem;">工程支撑资源 (ENGINEERING RESOURCE)</div>
  <div class="entry-page-purpose" style="font-size: 1.1rem; font-weight: 800; color: #0B1D47; margin-bottom: 0.75rem;">
    🎯 核心解决问题：如何正确测量门锁物理尺寸（背距、中心距、锁芯内外分段、面板与门厚），避免改装失败在毫米级公差上。
  </div>
  <p style="font-size: 0.9rem; color: #334155; line-height: 1.6; margin: 0 0 1rem;">
    改造失败绝大多数在毫米级几何干涉上，不在软件逻辑上。本指南定义必测 6 大核心尺寸、卡尺测量基准与允许公差带。
  </p>

  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 1.25rem;">
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">📋 现场测量推荐准备的工具</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><strong>数显游标卡尺</strong>：量测锁芯内外半长、方轴截面与导向板厚度（精度 0.05mm）</li>
        <li><strong>钢直尺与深度规</strong>：测量背距（Backset）、中心距（PZ）与扣盒口袋深度</li>
        <li><strong>拍照比对卡片</strong>：标准 ISO/IEC 7810 尺寸卡片作现场拍摄比例基准</li>
      </ul>
    </div>
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">⚖️ 数据置信度与下一步衔接</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><strong>官方资料</strong>：本页公差带对照 DIN 18251 与 ANSI/BHMA 现行标准规范；</li>
        <li><strong>二手参考与工程假设</strong>：部分实测建议值与估算模型均有标注；</li>
        <li><strong>未获取</strong>：部分冷门多点锁副锁偏心量与非标门缝，需遵循本文现场测量。</li>
      </ul>
    </div>
  </div>

  <div class="entry-page-nav-actions" style="display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center;">
    <a class="btn btn-primary" href="/zh/dimension-reference.html" style="text-decoration: none;">下一步: 2. 核对结构与尺寸（合流到研发主链）→</a>
    <a class="btn btn-secondary" href="/zh/identify.html" style="text-decoration: none;">← 上一步</a>
    <a class="btn btn-secondary" href="/zh/torque-current-estimate.html" style="text-decoration: none;">计算驱动参数 →</a>
    <a class="back-home-link" href="/zh/index.html" style="font-size: 0.85rem; color: #64748b; text-decoration: underline; margin-left: auto;">← 返回首页</a>
  </div>
</div>


改造失败在毫米上，不在软件上。以下是必须测量的项目、测量方法，以及你能承受多大误差。

## 工具

数显卡尺值得拥有；除锁芯长度外，钢直尺就够用。每测一项就拍一张带尺子的照片——当零件装不上时，你会需要这些证据。

## 六个关键测量

### 1. 背距

门边到钥匙孔或锁芯中心的距离。

| 数值 | 通常意味着 |
| --- | --- |
| 35–50 mm | uPVC 或复合门多点联动锁 |
| 55 mm | 欧洲大陆室内门 |
| 60 mm | 欧洲大陆外门，或新加坡 |
| 64 mm | 日本门 |
| 2-3/8 英寸（60 mm） | 北美住宅 |
| 2-3/4 英寸（70 mm） | 北美外门与商用 |

公差：约 ±1 mm。超出这个范围说明你面对的是另一种锁，而不是量错了。

### 2. 中心距

方轴（把手）孔中心到锁芯孔中心。这个尺寸决定把手能不能装，几乎没有公差。

- 72 mm —— 欧式室内门
- 78 mm —— 部分欧式旧系列
- 85 mm —— 亚洲插芯锁组常见
- 92 mm —— 欧式外门，以及英国多数 uPVC 门

在防火门上换锁时，为了改变这个数值而重新钻孔不是一个选项。

### 3. 锁芯长度

拆下门边中央的那一颗螺钉，把锁芯抽出来。从螺孔中心向两端分别测量，并同时记录两个数字——35/35、30/10、40/50。

绝不要只按总长订锁芯。总长相同但两段分配不同的两把锁芯不能互换。

对于改造电机，还要记录内侧锁芯突出面板（圆盖）多少——夹爪通常需要 3–10 mm。

### 4. 面板

门边可见的金属条。记录宽 × 长（欧洲常见 24 × 235 mm），以及端部是直角还是圆角。圆角面板装不进直角孔槽。

### 5. 方轴

把手转动的方杆。欧标五金为 8 mm；旧式与部分北美五金为 7 mm 或 5/16 英寸。量方形对边，并注意棱角是否磨损——磨损的方轴会在全新联轴器里打滑。

### 6. 门厚

在锁的位置测量，不要在门角，也不要包含翘起的贴皮。欧式室内门 38–50 mm；新加坡耐火门扇通常 42–50 mm；北美门 1-3/8 至 2 英寸。

## 两个容易被忘记的测量

**把手螺钉孔距** —— 上螺钉孔到下螺钉孔。在 uPVC 门上必不可少，205 mm 与 215 mm 都存在，而且看起来一模一样。

**与铁闸的净空** —— 任何朝金属防盗闸开启的门，关上闸门后量门把手到闸门把手的距离。如果小于 35 mm，那么无论数据表怎么写，厚实的推拉把手都装不上。

## 如何记录

按以下格式写成规格单：

```text
门：         木门，室内，厚 40 mm
锁族：       欧标槽型锁芯 + 插芯锁体
背距：       55 mm
中心距：     72 mm
锁芯：       35/35（总长 70 mm），应急功能：有
面板：       24 x 235 mm，圆角端
方轴：       8 mm 方形
标准：       DIN 18251 锁体，DIN 18252 锁芯
耐火：       否
```

这些信息足以让设计师在从未见过这扇门的情况下指定适配件，也正是识别向导复制到剪贴板的内容。

## 常见问题

**必须拆下锁才能测吗？**
不必，锁芯除外。其他项目都可以在打开门、锁具在原位的情况下测量。

**我的测量值介于两个标准值之间。**
那就再量一次——标准值都是整数，73 mm 的读数通常是用弯尺量出的 72 mm 锁。如果确实介于两者之间，说明是非标准或磨损严重的锁，应该更换锁体而不是做适配。

**哪个测量导致最多的改造失败？**
锁芯长度。它用两个数字表示，人们只记一个，结果夹爪离门面的距离就是错的。

<div class="step-nav-footer" style="display: flex; justify-content: space-between; align-items: center; margin-top: 36px; padding-top: 18px; border-top: 2px solid #e2e8f0; font-size: 0.88rem;">
  <a href="/zh/identify" style="padding: 8px 16px; background: #f1f5f9; color: #0f172a; text-decoration: none; border-radius: 6px; font-weight: 600; border: 1px solid #cbd5e1;">&larr; 上一步</a>
  <a href="/zh/dimension-reference" style="padding: 8px 16px; background: #2563eb; color: #ffffff; text-decoration: none; border-radius: 6px; font-weight: 600;">下一步: 2. 核对结构与尺寸（合流到研发主链）&rarr;</a>
</div>
