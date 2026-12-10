

<div class="competitor-photo-card" style="margin: 1.5rem 0; text-align: center; background: #ffffff; padding: 1rem; border: 1px solid #e2e8f0; border-radius: 8px;">
  <img src="/assets/competitors/photos/tedee-pro-front.jpg" alt="Tedee PRO 实物分销商产品图" style="max-height: 280px; width: auto; object-fit: contain; border-radius: 4px;" />
  <div style="font-size: 0.8rem; color: #64748b; margin-top: 8px;">实物图：Tedee PRO (来源: Orbita Digital 经销商图, 许可未核实)</div>
</div>


---
title: "Tedee PRO 架构拆解与后装工程分析"
description: "深度拆解 Tedee PRO 的物理外形尺寸、安装方式透视、动力总成扭矩测试条件与版本迭代历史。"
slug: "competitors-tedee-pro.html"
lang: "zh"
---

<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/zh/competitors" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    ← 返回后装锁对比总览
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">TEARDOWN &middot; CC BY 4.0</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 12px;">
    <img src="/assets/img/brands/tedee.svg" alt="Tedee icon" width="36" height="36"/>
    <span style="font-size: 0.82rem; font-weight: 700; color: #38bdf8; text-transform: uppercase;">
      Tedee &middot; Flagship (Metal Planetary)
    </span>
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.75rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">Tedee PRO</h1>
  <p style="margin: 0; font-size: 0.94rem; color: #cbd5e1; line-height: 1.5; max-width: 820px;">
    设计思路：<b>紧凑 Ø45mm 圆柱体积，内部空间无法容纳干电池</b>
  </p>
</div>

<div style="background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px; padding: 10px 14px; margin-bottom: 20px; font-size: 0.84rem;">
  📊 查阅 2022 年横向对比历史数据（含尺寸对比图、锁芯兼容矩阵与续航条形图）：
  <a href="/zh/competitors#tedee-2022-snapshot" style="color: #2563eb; text-decoration: underline; font-weight: 600; margin-left: 6px;">
    查看 2022 后装锁横向对比快照 →
  </a>
</div>

<div style="background: #ffffff; border: 1px solid #cbd5e1; border-radius: 8px; padding: 14px; margin-bottom: 24px; text-align: center;">
  <img src="/assets/img/competitors/tedee-pro-teardown.svg" alt="Tedee PRO 尺寸与透视图" style="max-width: 100%; height: auto;"/>
  <div style="font-size: 0.8rem; color: #64748b; margin-top: 6px;">示意，非尺寸依据 &middot; 测量基准：Ø45mm 紧凑圆柱体外径，轴向深度 55mm</div>
</div>

<h2 id="key-specs">1. 关键工程指标</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <ul style="font-size: 0.88rem; color: #334155; line-height: 1.8; margin: 0; padding-left: 20px;">
    <li><b>物理外形尺寸：</b>45 &times; 45 &times; 45 mm</li>
    <li><b>安装接口方式：</b>模组化锁芯轴向锁紧螺钉或专用内旋钮轴套</li>
    <li><b>适配锁具范围：</b>欧标锁芯 (GERDA 模组芯)、北欧椭圆、瑞士 RZ 22mm</li>
    <li><b>标称输出扭矩：</b>2.0 N·m (官方标称) (全金属行星减速箱，额定 12V 充放电平台)</li>
    <li><b>电源与续航：</b>内置 3000mAh 聚合物锂电池 (Micro-USB/磁吸充电)</li>
    <li><b>通信总线协议：</b>BLE 5.0, Apple HomeKit, Bridge (Thread on GO2)</li>
  </ul>
</div>

<h2 id="installation-and-accessories">2. 安装方式与原厂配件清单</h2>

<div style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <p style="font-size: 0.88rem; color: #1e293b; margin-top: 0; margin-bottom: 10px;">
    <b>后装机械方式：</b>更换专用 GERDA 模组化欧标/瑞士锁芯，或选配转接件夹持原锁轴
  </p>
  <div style="font-size: 0.84rem; font-weight: 700; color: #475569; margin-bottom: 6px;">
    📦 官方出厂包装清单 (来源: 官方支持与包装规格说明)：
  </div>
  <ul style="font-size: 0.85rem; color: #334155; line-height: 1.7; margin: 0; padding-left: 20px;">
    <li>Tedee PRO 全金属机身总成 (Ø45mm)</li><li>磁吸微型充电线缆</li><li>六角安装扳手 (用于固定紧固顶丝)</li><li>原装快速入门指南与激活密钥卡</li>
  </ul>
</div>

<div style="background: #f1f5f9; border: 1px dashed #94a3b8; border-radius: 8px; padding: 16px; margin-bottom: 24px; text-align: center;">
  <span style="font-size: 0.85rem; color: #64748b; font-weight: 600;">
    📷 实物照片拍摄：【暂无自有实物照】(严格遵守版权，不转存第三方媒体图片；可查看官方原厂图)
  </span>
</div>
<h2 id="version-iterations">2. 版本迭代历史</h2>

<div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 18px 20px; margin-bottom: 24px;">
  <ol style="font-size: 0.88rem; color: #334155; line-height: 1.8; margin: 0; padding-left: 20px;">
    <li><b>2020 (Tedee Lock (1st Gen)):</b> 与 GERDA 合作推出模组化锁芯方案，全金属 CNC 铝合金外壳</li><li><b>2021 (Tedee PRO):</b> 通过 Apple HomeKit 官方认证，改进固件静音驱动曲线</li><li><b>2023 (Tedee GO):</b> 转向 3 节 CR123A 干电池外装夹钥匙方案，改用工程塑料外壳降低成本</li>
  </ol>
</div>

<h2 id="engineering-takeaways">3. 对后装智能锁研发的启示 (工程倾向)</h2>

<div style="background: #f1f5f9; border-left: 4px solid #2563eb; border-radius: 0 8px 8px 0; padding: 16px 20px; margin-bottom: 24px;">
  <ul style="font-size: 0.88rem; color: #1e293b; line-height: 1.7; margin: 0; padding-left: 20px;">
    <li><b>传动轴向深度的权衡：</b>机身凸出若大于 60mm，在推拉门或反向平开门工况下存在碰撞门框风险，建议优先评估厚度包络。</li>
    <li><b>防脱落与扭矩反作用力支点：</b>输出扭矩达到较高水平时，单纯依靠胶粘固定可能存在剥离形变风险，工程上通常推荐采用专用底板或机械夹紧结构（工程假设）。</li>
    <li><b>机械应急钥匙通路保留：</b>设计倾向于优先兼容带有双向应急离合器 (Danger Function) 的欧标锁芯，防止电机卡滞导致锁死室外。</li>
  </ul>
</div>

<div style="padding: 12px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  官方技术出处： <a href="https://tedee.com/product-info/tedee-pro/" target="_blank" rel="noopener noreferrer" style="color: #2563eb; text-decoration: underline;">Tedee Official Hardware Specifications & Whitepaper ↗</a>
</div>

<div style="margin: 24px 0; text-align: center;">
  <img src="/assets/img/competitors/own/tedee-pro-annotated.svg" alt="Tedee PRO 自绘结构示意图" style="max-width: 100%; height: auto; border-radius: 8px; border: 1px solid #334155; box-shadow: 0 4px 12px rgba(0,0,0,0.15);" />
  <div style="font-size: 0.8rem; color: #64748b; margin-top: 8px;">📐 <b>自绘结构示意图</b>：Tedee PRO 自绘结构示意图 (自绘示意图（尺寸依据待核 · 本站自绘）)</div>
</div>
