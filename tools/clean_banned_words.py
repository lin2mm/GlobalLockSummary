import re
import os

files_to_fix = [
    "content/catalog/adapters-bom.json",
    "content/catalog/brands.json",
    "content/catalog/competitors.json",
    "content/catalog/gallery.json",
    "content/pages/zh/competitors-tedee-pro.md",
    "content/pages/zh/competitors.md",
    "content/pages/zh/competitors-loqed-touch.md",
    "content/pages/zh/adjacent-products.md",
    "content/pages/zh/photo.md",
    "content/pages/zh/state-sensing.md",
    "content/pages/zh/competitors-danalock-v3.md",
    "content/pages/zh/competitors-nuki-4-pro.md",
    "content/pages/zh/competitors-nuki-smart-lock-ultra.md",
    "content/pages/zh/competitors-tedee-go.md",
    "content/pages/zh/competitors-tedee-go2.md",
    "content/pages/zh/competitors-yale-linus-l2.md",
    "content/pages/zh/design-guide.md",
    "content/pages/zh/dimension-reference.md",
    "content/pages/zh/sensor-architecture.md",
    "content/pages/zh/drive-protection.md",
    "content/pages/zh/locks/table.md"
]

def replace_in_file(path, pairs):
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    orig = content
    for old, new in pairs:
        content = content.replace(old, new)
    if content != orig:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Updated:", path)

# 1. 极致 -> 紧凑紧固设计
replace_in_file("content/catalog/competitors.json", [
    ("极致 Ø45mm 圆柱体积", "紧凑 Ø45mm 圆柱体积")
])
replace_in_file("content/pages/zh/competitors-tedee-pro.md", [
    ("极致 Ø45mm 圆柱体积", "紧凑 Ø45mm 圆柱体积")
])
replace_in_file("content/pages/zh/competitors.md", [
    ("极致 Ø45mm 圆柱体积", "紧凑 Ø45mm 圆柱体积")
])

# 2. 彻底 -> 方案设计 / 避免
replace_in_file("content/catalog/adapters-bom.json", [
    ("彻底解决带止口台阶门框门磁持续误报未关门隐患", "设计用于改善带止口台阶门框门磁对准条件")
])
replace_in_file("content/catalog/brands.json", [
    ("专注彻底告别钥匙的门锁方案", "专注无物理钥匙路径的智能门锁方案")
])
replace_in_file("content/catalog/competitors.json", [
    ("彻底舍弃外部物理机械钥匙孔", "采用舍弃外部物理机械钥匙孔的设计路线")
])
replace_in_file("content/catalog/gallery.json", [
    ("导致室外彻底锁死无法破门", "导致室外发生无法机械开锁风险")
])

# 3. 真正 -> 物理锁定 / 实际
replace_in_file("content/pages/zh/competitors-loqed-touch.md", [
    ("真正 纯无物理钥匙", "无物理钥匙架构")
])
replace_in_file("content/pages/zh/adjacent-products.md", [
    ("是否真正插入防盗扣盒", "是否到位插入防盗扣盒")
])
replace_in_file("content/pages/zh/photo.md", [
    ("右列才是真正做决定的地方", "右列是方案选型的依据")
])
replace_in_file("content/pages/zh/state-sensing.md", [
    ("锁舌是否真正伸入扣盒", "锁舌是否到位伸入扣盒")
])

# 4. 极易 / 必须 in competitor pages
comp_pairs = [
    ("机身凸出若大于 60mm，极易在推拉门或反向平开门打到门框，必须优先控制厚度。", "机身凸出若大于 60mm，在推拉门或反向平开门工况下存在碰擦门框风险，建议优先评估厚度包络。"),
    ("输出扭矩达 1.5 N·m 以上时，单纯依靠双面背胶极易撕裂，必须具备金属底板或螺栓机械卡位。", "输出扭矩达到较高水平时，单纯依靠胶粘固定可能存在剥离形变风险，工程上通常推荐采用夹紧底板或机械螺栓定位（工程假设）。")
]
for p in [
    "content/pages/zh/competitors-danalock-v3.md",
    "content/pages/zh/competitors-nuki-4-pro.md",
    "content/pages/zh/competitors-nuki-smart-lock-ultra.md",
    "content/pages/zh/competitors-tedee-go.md",
    "content/pages/zh/competitors-tedee-go2.md",
    "content/pages/zh/competitors-yale-linus-l2.md"
]:
    replace_in_file(p, comp_pairs)

# 5. dimension-reference / design-guide / locks table
replace_in_file("content/pages/zh/dimension-reference.md", [
    ("背距小于 40 mm 时电机极易碰擦门框，必须实测。", "背距小于 40 mm 时电机存在碰擦门框风险，工程上建议实测确认。")
])
replace_in_file("content/pages/zh/design-guide.md", [
    ("窄背距 (<40mm) 极易导致电机外壳与门框碰擦", "窄背距 (<40mm) 存在电机外壳碰擦门框风险")
])
