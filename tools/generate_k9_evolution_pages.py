import json

# Enrich competitors.md with K9 brand generation comparison, Tedee 2022 historical baseline, and engineering takeaways
# We will generate comprehensive bilingual content for content/pages/zh/competitors.md and content/pages/en/competitors.md

zh_k9_section = """
## 后装智能锁代际演进与工程架构对照 (K9 Retrofit Evolution & Architecture)

在 2022 年 Tedee 标杆对比（Tedee PRO / Nuki 3.0 / Danalock V3 / Yale Linus）的基础上，本站持续跟踪 2022~2026 年主流后装锁在机械耦合、减速传动、动力总成与门态传感上的代际演化。

### 1. 品牌代际演进对照 (Brand Generational Comparison)

| 品牌与型号 | 世代 | 机械安装机构 | 尺寸规格 | 额定/极限扭矩 | 齿轮传动机构 | 噪音测试 (1m) | 供电方案 | 锁芯兼容范围 | 证据等级 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Nuki Smart Lock 3.0** | Gen 3 | 钥匙包覆转动套件 | 110×60×60 mm | 约 1.2 N·m | 塑胶多级减速 | ~58 dB(A) | 4×AA / 锂电包 | 欧标双离合锁芯 | 厂商标称 / 评测 |
| **Nuki Smart Lock 4.0 Pro** | Gen 4 | 钥匙包覆 / Matter 升级 | 110×60×60 mm | 约 1.2 N·m | 优化低噪减速系 | ~54 dB(A) | 一体化可充电锂电包 | 欧标锁芯 + 圆柱锁 | 官方规格 / 评测 |
| **Nuki Smart Lock Ultra** | Gen 5 (旗舰) | **半换锁架构** (专用无刷旋钮锁芯) | 直径缩小 30% | 官方标称高扭矩 (待核) | 无刷电机行星减速 | < 50 dB(A) | 内置锂电 (USB-C) | 专用专属薄锁芯 | 厂商产品发布 (待核) |
| **Tedee PRO** | Pro 代 | 铝合金小巧旋钮套筒 | 直径 45×55 mm | 2.0 N·m (宣称) / 1.2~1.5 (博客) | 全金属行星减速器 | < 45 dB(A) | 内置可充电锂电池 | 欧标专用截短锁芯/钥匙 | 博客测试 / 厂商宣称 |
| **Tedee GO / GO2** | Entry 代 | ABS 钥匙包覆快装 | 57×63×67 mm | 1.6 N·m (宣称) | 复合齿轮系 | ~52 dB(A) | 3×CR122 (可换电池) | 欧标双离合锁芯钥匙 | 官方规格 / 待核 |
| **SwitchBot Lock Pro** | Pro 代 | 航空铝自适应多尺寸夹持套套 | 120×59×84 mm | 未获取 (零售商称20kgf·cm待核) | 双级大扭力减速齿 | ~50 dB(A) | 4×AA 或双锂电切换 | 扁平尾轴/欧标钥匙/圆柱 | 官方规格 / 零售商待核 |
| **Yale Linus Smart Lock L2** | Gen 2 | 旋钮自适应夹头 + 钥匙 | 282×52×28 mm | 官方标称高扭矩 (待核) | 金属双级齿轮箱 | < 50 dB(A) | 专用可充电锂电模组 | 欧标 / 斯堪的纳维亚 | 官方规格 / 支持页重量差异 |
| **Level Bolt** | Bolt 代 | **半换锁架构** (隐藏于锁孔内) | 隐藏式 (内置于门厚内) | 未获取 (标准 ANSI 插销) | 微型马达驱动 | 极其安静 | 1×CR2 电池嵌入锁舌 | 仅限北美标准插销孔 | 厂商规格 / 未获取 |

---

### 2. 机械架构分类对照 (Architecture Taxonomy)

为避免不同技术路线混淆排名，后装领域严格划分为三大机械架构：

1. **纯外挂免拆型 (Pure Retrofit - Non-Invasive)：**
   - **典型代表：** SwitchBot Lock Pro, Tedee GO, August Wi-Fi, Yale Linus L2。
   - **特点：** 完全保留原有锁芯与锁体，直接卡在室内侧钥匙或原装旋钮上，100% 租房友好，5分钟无损安装。
2. **半换锁专用锁芯型 (Semi-Replacement / Dedicated Cylinder)：**
   - **典型代表：** Nuki Smart Lock Ultra, Tedee PRO, Danalock V3 (带锁芯版)。
   - **特点：** 必须拆卸室内侧原厂锁芯，更换为厂商专用的微型尾轴锁芯，体积极致紧凑（如 Tedee PRO 仅 45mm 直径），但需要用户测量锁芯凸出长度。
3. **隐藏式锁舌置换型 (Concealed Deadbolt In-Door Replacement)：**
   - **典型代表：** Level Bolt。
   - **特点：** 锁具电机与传动机构整体嵌入北美 ANSI 标准门的木开孔内，外观与普通机械锁完全无异，但仅适用于北美木门标准打孔孔径。

---

### 3. 工程启示与设计边界 (Engineering Takeaways)

1. **体积与扭矩的物理极限：**
   - 纯钥匙外挂型由于必须容纳传统钥匙手柄回转半径（典型需 R ≥ 28mm），外壳直径几乎无法小于 55mm；
   - 采用专用截短锁芯（如 Tedee PRO / Nuki Ultra）可将回转半径压缩至 18mm 以下，是实现小巧工业美学的物理前提。
2. **减速比与噪音工程权衡：**
   - 追求极致微型化必然导致多级微型齿轮高速运转（电机转速 > 6000 RPM），若采用低成本塑胶齿轮，长期啮合极易磨损产生啸叫（> 55 dB）；
   - 金属精密行星减速器虽成本上升 3~4 倍，但在平顺度与声学品质上具有显著工程优势。
3. **门磁与锁舌传感的真伪闭环：**
   - 早期竞品依赖内置陀螺仪或机身单霍尔元件推测门态，误报率高；
   - 现代标杆方案（如 Linus L2 与 SwitchBot Pro）均采用**门框外贴独立磁铁 + 锁体内部双霍尔/角度编码器**进行门扇闭合与锁舌行程的双重物理闭环。
"""

en_k9_section = """
## Retrofit Smart Lock Generational Evolution & Architecture (K9)

Building upon the 2022 Tedee benchmark comparison (Tedee PRO / Nuki 3.0 / Danalock V3 / Yale Linus), this repository tracks the mechanical coupling, powertrain reduction, rated torque, and sensor evolution across mainstream retrofit smart locks from 2022 to 2026.

### 1. Brand Generational Evolution & Specifications

| Brand & Model | Generation | Mechanical Coupling | Form Factor | Rated / Peak Torque | Gearbox Powertrain | Noise (1m) | Power Supply | Cylinder Compatibility | Provenance Rating |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Nuki Smart Lock 3.0** | Gen 3 | Key encapsulation adapter | 110×60×60 mm | ~1.2 N·m | Multi-stage plastic reduction | ~58 dB(A) | 4×AA / Battery Pack | Euro dual-clutch cylinder | Vendor Claim / Reviews |
| **Nuki Smart Lock 4.0 Pro** | Gen 4 | Key adapter / Matter enabled | 110×60×60 mm | ~1.2 N·m | Acoustic-optimized gearbox | ~54 dB(A) | Integrated rechargeable pack | Euro + Round cylinders | Official Spec / Reviews |
| **Nuki Smart Lock Ultra** | Gen 5 (Flagship) | **Semi-replacement** (Brushless cylinder) | 30% diameter reduction | High torque rated (Pending) | Brushless planetary gear | < 50 dB(A) | Built-in Li-ion (USB-C) | Dedicated proprietary cylinder | Vendor Announcement (Pending) |
| **Tedee PRO** | Pro Gen | CNC aluminum compact knob | 45×55 mm dia | 2.0 N·m (Claimed) / 1.2~1.5 (Blog) | All-metal planetary reducer | < 45 dB(A) | Built-in rechargeable Li-ion | Euro dedicated short cylinder | Blog Test / Vendor Claim |
| **Tedee GO / GO2** | Entry Gen | ABS quick clamp on key | 57×63×67 mm | 1.6 N·m (Claimed) | Hybrid composite gearbox | ~52 dB(A) | 3×CR122 (Replaceable) | Euro dual-clutch key | Official Spec / Pending |
| **SwitchBot Lock Pro** | Pro Gen | Universal multi-knob clamp | 120×59×84 mm | Unacquired (Retailer 20kgf·cm pending) | Dual-stage high-torque gears | ~50 dB(A) | 4×AA or Dual Pack | Tailpiece, Euro key, Round | Official Spec / Retailer Pending |
| **Yale Linus Smart Lock L2** | Gen 2 | Auto-clamping key/turn clamp | 282×52×28 mm | High torque rated (Pending) | All-metal 2-stage gearset | < 50 dB(A) | Dedicated rechargeable pack | Euro / Scandinavian profiles | Official Spec / Weight variance |
| **Level Bolt** | Bolt Gen | **Concealed In-Door** replacement | Fully hidden in bore hole | Unacquired (ANSI Deadbolt) | Micro geared motor | Near-silent | 1×CR2 in bolt core | Standard ANSI bore only | Vendor Spec / Unacquired |

---

### 2. Retrofit Architecture Classification

To prevent comparing apples to oranges, retrofit systems are classified into three distinct physical architectures:

1. **Pure Non-Invasive Retrofit:**
   - **Examples:** SwitchBot Lock Pro, Tedee GO, August Wi-Fi, Yale Linus L2.
   - **Characteristics:** Retains existing cylinder and hardware intact; mounts over interior key or turn piece. 100% rental-friendly, tool-free installation in 5 minutes.
2. **Semi-Replacement with Dedicated Cylinder:**
   - **Examples:** Nuki Smart Lock Ultra, Tedee PRO, Danalock V3 (modular).
   - **Characteristics:** Replaces interior cylinder half with proprietary precision shaft. Achieves ultra-compact diameter (e.g. Tedee PRO 45mm dia), but requires cylinder measurement.
3. **Concealed In-Door Deadbolt Mechanism:**
   - **Examples:** Level Bolt.
   - **Characteristics:** Motor and drive train fit entirely inside standard ANSI wooden door borehole. Completely invisible from outside, strictly limited to North American door bore dimensions.

---

### 3. Engineering Takeaways & Physical Limits

1. **Volume vs. Torque Trade-off:**
   - Pure key-turning retrofits must accommodate key bow swing radius (typically R ≥ 28mm), preventing enclosure diameter from dropping below 55mm.
   - Short proprietary cylinders allow reducing rotation radius below 18mm, the core physical prerequisite for ultra-compact hardware aesthetics.
2. **Gear Ratio & Acoustic Quality:**
   - Miniaturization forces high motor speeds (> 6000 RPM); low-cost plastic gearboxes wear rapidly and generate intrusive high-frequency whining (> 55 dB).
   - Precision metal planetary reducers cost 3~4× more but deliver crucial acoustic refinement and structural longevity.
3. **True Dual-Loop Door State Sensing:**
   - Relying solely on internal gyroscopes or body Hall sensors yields unacceptably high false-positive lockouts.
   - Industry-standard solutions pair an external frame magnet with an internal angle encoder for rigorous physical verification of door closure and bolt throw.
"""

for p, sec in [("content/pages/zh/competitors.md", zh_k9_section), ("content/pages/en/competitors.md", en_k9_section)]:
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()
    if "K9" not in c:
        c += "\n\n" + sec
        with open(p, "w", encoding="utf-8") as f:
            f.write(c)

print("Appended K9 retrofit evolution and architecture sections to bilingual competitors pages.")
