import re

file_path = 'content/pages/en/adapters.md'
with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

replacements = [
    # ADP-04
    ('北美 (US/CA)', 'North America (US/CA)'),
    ('北美 ANSI Deadbolt 十字/扁条万向阶梯适配盘 (Universal Tailpiece Cam)', 'ANSI Deadbolt Universal Flat / Cross Stepped Tailpiece Cam (ADP-04)'),
    ('⌖ 扁槽宽度 2.2mm / 4.5mm', '⌖ Slot Width 2.2mm / 4.5mm'),
    ('🔩 铝合金', '🔩 Aviation 6061-T6 Al'),

    # ADP-06
    ('欧陆五国 (Continental Europe)', 'Continental Europe (DACH / FR / ES)'),
    ('欧标双向锁芯钥匙柄薄形夹持爪 (Nuki-Style Key Clamp)', 'Euro Profile Dual-Clutch Key Grip Clamp Adapter (ADP-06)'),
    ('⌖ 钥匙插槽深度 18mm', '⌖ Key Blade Depth 18mm'),
    ('🔩 航空铝', '🔩 CNC Anodized Al'),

    # ADP-03
    ('日本 (JP)', 'Japan (JP - MIWA / GOAL)'),
    ('日本 MIWA B5 防盗捏合旋钮双侧斜坡抓手 (Pinch Gripper)', 'Japan MIWA B5 Anti-Pinch Turn Cam Gripper (ADP-03)'),
    ('⌖ 抓持跨度 28-34mm', '⌖ Grip Span 28-34mm'),
    ('🔩 POM 赛钢', '🔩 Precision POM'),

    # ADP-07
    ('全球通用 (Global)', 'Global Universal Field Fit'),
    ('门框扣盒可调不锈钢垫片组 (Strike Plate Shims & Spacers)', 'Stainless Steel Adjustable Strike Plate Shim Set (ADP-07)'),
    ('⌖ 厚度规格 0.5/1.0/1.5mm', '⌖ Thickness 0.5 / 1.0 / 1.5mm'),
    ('🔩 304 不锈钢', '🔩 SUS304 Stainless Steel'),

    # ADP-05
    ('澳洲 / 新西兰 (AU/NZ)', 'Australia & New Zealand (AU/NZ)'),
    ('澳式 Lockwood 001/355 水滴形大旋钮转接夹具 (Teardrop Turn Adapter)', 'Lockwood 001 / 355 Teardrop Knob Adapter Chuck (ADP-05)'),
    ('⌖ 内腔尺寸 48x34mm 水滴形', '⌖ Teardrop Bore 48x34mm'),
    ('🔩 尼龙加纤 PA66-GF30', '🔩 Reinforced PA66-GF30'),

    # ADP-01
    ('法国 / 比利时 (FR/BE)', 'France & Belgium (FR/BE)'),
    ('法国 7mm 转 8mm 方轴开槽变径套管 (Spindle Adapter Sleeve)', '7mm to 8mm Slotted Square Spindle Adapter Sleeve (ADP-01)'),
    ('⌖ 内径 7mm / 外径 8mm', '⌖ ID 7mm / OD 8mm'),
    ('🔩 镀锌钢', '🔩 Zinc-Plated Hardened Steel'),

    # ADP-02
    ('德国 / 奥地利 / 瑞士 (DE/AT/CH)', 'Germany / Austria / Switzerland (DE/AT/CH)'),
    ('德国 8mm 转 9mm 防火逃生方轴加粗套管 (DIN Panik Sleeve)', '8mm to 9mm DIN 18273 Fire Panic Spindle Sleeve (ADP-02)'),
    ('⌖ 内径 8mm / 外径 9mm', '⌖ ID 8mm / OD 9mm'),
    ('🔩 淬火碳钢', '🔩 Quenched Carbon Steel'),

    # ADP-08
    ('拉美 / 东南亚 (LatAm / SE Asia)', 'Latin America & Southeast Asia (LatAm / SEA)'),
    ('拉美/亚太超薄夹板门贯穿防压溃加强圈 (Door Reinforcement Escutcheon)', 'Anti-Crush Escutcheon & Through-Bolt Reinforcement Collar (ADP-08)'),
    ('⌖ 内径 54mm / 外径 65mm', '⌖ ID 54mm / OD 65mm'),
    ('🔩 冲压钢板', '🔩 Stamped Carbon Steel'),

    # ADP-09
    ('欧洲 / 英国 (Europe / UK PVC-U & Composite Doors)', 'Europe & UK (PVC-U & Composite Doors)'),
    ('欧标多点联动门下沉抬把手助力扭簧机构 (Lift-to-Lock Pre-load Lever)', 'Multipoint Lift-to-Lock Torque Pre-load Assist Spring (ADP-09)'),
    ('⌖ 预紧扭矩 1.2 N·m', '⌖ Pre-load Torque 1.2 N·m'),
    ('🔩 弹簧钢 65Mn', '🔩 65Mn High-Carbon Spring Steel'),

    # ADP-10
    ('澳洲 / 新西兰 / 英国 (AU/NZ/UK)', 'Oceania & UK (AU/NZ/UK)'),
    ('澳洲旧锁改造成品金属遮盖修饰大背板 (Retrofit Escutcheon Cover Plate)', 'Architectural Retrofit Escutcheon Oversized Cover Plate (ADP-10)'),
    ('⌖ 覆盖尺寸 260x65mm', '⌖ Cover Dimensions 260x65mm'),
    ('🔩 拉丝不锈钢', '🔩 Brushed SUS304 Steel'),

    # ADP-11
    ('中东海湾 / 欧洲实木排屋 (GCC 70~100mm / Europe Thick Timber)', 'Middle East GCC & Europe (Thick Doors 70~100mm)'),
    ('超厚门超长高碳钢预截槽方轴与螺栓包 (Ultra-Thick Door Long-Spindle Kit)', 'Ultra-Thick Door Pre-grooved Long Spindle & Breakable Bolt Kit (ADP-11)'),
    ('⌖ 门厚适用 70-110mm', '⌖ Door Thickness 70-110mm'),
    ('🔩 45# 中碳钢', '🔩 45# Medium Carbon Steel'),

    # ADP-12
    ('全球通用 (Global Composite & Rebated Doors)', 'Global (Composite & Rebated Doors)'),
    ('门框高低差可调节 3D 悬臂门磁延伸支架 (Adjustable Door Sensor Extension Bracket)', '3D Cantilever Adjustable Door Sensor Offset Extension Bracket (ADP-12)'),
    ('⌖ 悬臂调节跨度 10-35mm', '⌖ Cantilever Offset 10-35mm'),
    ('🔩 阻燃 ABS+PC', '🔩 Fire-Retardant ABS+PC')
]

for old, new in replacements:
    assert old in text, f'Failed to find: {old}'
    text = text.replace(old, new)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(text)

print("Successfully localized content/pages/en/adapters.md!")
