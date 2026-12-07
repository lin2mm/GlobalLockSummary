import re

with open('content/pages/zh/design-guide.md') as f:
    zh = f.read()

with open('content/pages/en/design-guide.md') as f:
    en = f.read()

# Helper link tag
def link_tag(href, text_zh="详情 →", text_en="Details &rarr;"):
    return f' <a href="{href}" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">{text_zh}</a>'

def link_tag_en(href):
    return f' <a href="{href}" style="color: #2563eb; text-decoration: underline; font-weight: 600; font-size: 0.80rem; margin-left: 6px;">Details &rarr;</a>'

# 1. Update Table 1 in ZH:
# A. 欧标圆柱 -> /zh/euro-locks-catalog
# B. 多点联动锁 -> /zh/multipoint-locks
# C. 非欧标圆柱体 -> /zh/locks/nordic-oval-cylinder / /zh/locks/swiss-round-cylinder
# 专项排除 -> /zh/euro-locks-overview#safety-alert

zh = zh.replace(
    'DIN 18251 / 18252 (17×33mm)</td>',
    f'DIN 18251 / 18252 (17×33mm){link_tag("/zh/euro-locks-catalog")}</td>'
)
zh = zh.replace(
    'uPVC / 复合门 (Winkhaus, FUHR)</td>',
    f'uPVC / 复合门 (Winkhaus, FUHR){link_tag("/zh/multipoint-locks")}</td>'
)
zh = zh.replace(
    '北欧椭圆、瑞士 RZ Ø22、英标椭圆</td>',
    f'北欧椭圆、瑞士 RZ Ø22、英标椭圆 <a href="/zh/locks/nordic-oval-cylinder" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">北欧详情 →</a> <a href="/zh/locks/swiss-round-cylinder" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">瑞士详情 →</a> <a href="/zh/locks/uk-oval-cylinder" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">英标(待核) →</a></td>'
)
zh = zh.replace(
    '英式 5 拨杆、外装夜闩、自动多点、逃生/防火门</td>',
    f'英式 5 拨杆、外装夜闩、自动多点、逃生/防火门{link_tag("/zh/euro-locks-overview#safety-alert", "安全警示 →")}</td>'
)

# 2. Update Table 2 in ZH (5 measurements):
# Row 1: 锁芯内外半长 -> /zh/measure#3-锁芯长度
# Row 2: 旋钮外径与外凸高 -> /zh/measure#5-方轴
# Row 3: 背距与中心距 -> /zh/measure#1-背距 / /zh/multipoint-locks#pz-pending-note
# Row 4: 扣盒深度与锁舌端面宽 -> /zh/measure#4-面板
# Row 5: 门缝净间隙 -> /zh/measure#6-门厚

zh = zh.replace(
    '以 M5 螺钉孔为中心；内侧 A + 外侧 B (如 30/30, 35/45 mm)</td>',
    f'以 M5 螺钉孔为中心；内侧 A + 外侧 B (如 30/30, 35/45 mm){link_tag("/zh/measure#3-锁芯长度")}</td>'
)
zh = zh.replace(
    '旋钮外径 Ø28–34 mm；外凸高度通常 18–28 mm</td>',
    f'旋钮外径 Ø28–34 mm；外凸高度通常 18–28 mm{link_tag("/zh/measure#5-方轴")}</td>'
)
zh = zh.replace(
    '背距 35/45/55/65 mm；中心距 PZ 72/92 mm（英国多点未获取，需实测）</td>',
    f'背距 35/45/55/65 mm；中心距 PZ 72/92 mm（英国多点未获取，需实测）{link_tag("/zh/measure#1-背距", "量背距 →")}{link_tag("/zh/multipoint-locks#pz-pending-note", "PZ待核 →")}</td>'
)
zh = zh.replace(
    '欧洲扣盒深度未获取，需实测；主锁舌宽约 10–12 mm</td>',
    f'欧洲扣盒深度未获取，需实测；主锁舌宽约 10–12 mm{link_tag("/zh/measure#4-面板")}</td>'
)
zh = zh.replace(
    '门扇与门框间隙通常要求 2.5–4.5 mm</td>',
    f'门扇与门框间隙通常要求 2.5–4.5 mm{link_tag("/zh/measure#6-门厚")}</td>'
)

# 3. Update Table 3 in ZH (Torque):
# Row 1: EN 12209 钥匙操作最大扭矩 -> /zh/sources/src-en-12209
# Row 2: Nuki 官方标定扭矩 -> /zh/tedee-2022-smart-locks-compared#tedee-matrix
# Row 3: Tedee 2022 文章评测横测 -> /zh/tedee-2022-smart-locks-compared#tedee-matrix
# Row 4: Tedee GO2 官方额定扭矩 -> /zh/tedee-2022-smart-locks-compared#tedee-matrix
# Row 5: 某电机厂博客经验参考 -> /zh/torque-current-estimate#empirical-benchmarks
# Row 6: 老旧门变形/卡死实测扭矩 -> /zh/torque-current-estimate#empirical-benchmarks

zh = zh.replace(
    '≤ 1.5 N·m</td>',
    f'≤ 1.5 N·m{link_tag("/zh/sources/src-en-12209", "来源卡 →")}</td>'
)
zh = zh.replace(
    '2.0 N·m</td>',
    f'2.0 N·m{link_tag("/zh/tedee-2022-smart-locks-compared#tedee-matrix")}</td>'
)
zh = zh.replace(
    '≥ 1.2 N·m (Tedee 称达 1.5 N·m)</td>',
    f'≥ 1.2 N·m (Tedee 称达 1.5 N·m){link_tag("/zh/tedee-2022-smart-locks-compared#tedee-matrix")}</td>'
)
zh = zh.replace(
    '1.6 N·m</td>',
    f'1.6 N·m{link_tag("/zh/tedee-2022-smart-locks-compared#tedee-matrix")}</td>'
)
zh = zh.replace(
    '闩锁 0.3–0.6；死栓 0.8–1.5 N·m</td>',
    f'闩锁 0.3–0.6；死栓 0.8–1.5 N·m{link_tag("/zh/torque-current-estimate#empirical-benchmarks")}</td>'
)
zh = zh.replace(
    '未获取 (实测待核)</td>',
    f'未获取 (实测待核){link_tag("/zh/torque-current-estimate#empirical-benchmarks")}</td>'
)

# 4. Update Table 4 in ZH (Current calculation):
# All rows point to /zh/torque-current-estimate
zh = zh.replace(
    '约 0.97 A</td>',
    f'约 0.97 A{link_tag("/zh/torque-current-estimate#model-calculation-table")}</td>'
)
zh = zh.replace(
    '约 1.21 A</td>',
    f'约 1.21 A{link_tag("/zh/torque-current-estimate#model-calculation-table")}</td>'
)
zh = zh.replace(
    '约 1.62 A</td>',
    f'约 1.62 A{link_tag("/zh/torque-current-estimate#model-calculation-table")}</td>'
)
zh = zh.replace(
    '约 2.43 A</td>',
    f'约 2.43 A{link_tag("/zh/torque-current-estimate#model-calculation-table")}</td>'
)

# 5. Update Table 5 in ZH (Compliance):
# RED -> /zh/retrofit-index#node-7
# CRA -> /zh/retrofit-index#node-7
# Battery -> /zh/retrofit-index#node-7
# Transport -> /zh/retrofit-index#node-7
# Matter -> /zh/retrofit-index#node-6
# EN 16867 -> /zh/retrofit-index#node-7

zh = zh.replace(
    '2025 年 8 月起全面强制</td>',
    f'2025 年 8 月起全面强制{link_tag("/zh/retrofit-index#node-7", "合规索引 →")}</td>'
)
zh = zh.replace(
    '报告义务 2026-09-11；全面适用 2027-12-11</td>',
    f'报告义务 2026-09-11；全面适用 2027-12-11{link_tag("/zh/retrofit-index#node-7", "合规索引 →")}</td>'
)
zh = zh.replace(
    '2027-02-18 起强制生效</td>',
    f'2027-02-18 起强制生效{link_tag("/zh/retrofit-index#node-7", "合规索引 →")}</td>'
)
zh = zh.replace(
    '长期现行基准</td>',
    f'长期现行基准{link_tag("/zh/retrofit-index#node-7", "合规索引 →")}</td>'
)
zh = zh.replace(
    '生态准入要求</td>',
    f'生态准入要求{link_tag("/zh/retrofit-index#node-6", "生态索引 →")}</td>'
)
zh = zh.replace(
    '自愿性标准</td>',
    f'自愿性标准{link_tag("/zh/retrofit-index#node-7", "合规索引 →")}</td>'
)

with open('content/pages/zh/design-guide.md', 'w') as f:
    f.write(zh)
print("Updated content/pages/zh/design-guide.md with quick lookup links!")

# Now EN counterpart:
en = en.replace(
    'DIN 18251 / 18252 (17×33mm)</td>',
    f'DIN 18251 / 18252 (17×33mm){link_tag_en("/en/euro-locks-catalog")}</td>'
)
en = en.replace(
    'uPVC / Composite doors (Winkhaus, FUHR)</td>',
    f'uPVC / Composite doors (Winkhaus, FUHR){link_tag_en("/en/multipoint-locks")}</td>'
)
en = en.replace(
    'Nordic oval, Swiss RZ Ø22, UK oval</td>',
    f'Nordic oval, Swiss RZ Ø22, UK oval <a href="/en/locks/nordic-oval-cylinder" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Nordic &rarr;</a> <a href="/en/locks/swiss-round-cylinder" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Swiss &rarr;</a> <a href="/en/locks/uk-oval-cylinder" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">UK(Pending) &rarr;</a></td>'
)
en = en.replace(
    'UK 5-lever, rim nightlatch, auto-multipoint, panic/fire doors</td>',
    f'UK 5-lever, rim nightlatch, auto-multipoint, panic/fire doors <a href="/en/euro-locks-overview#safety-alert" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Safety Alert &rarr;</a></td>'
)

# Table 2 EN
en = en.replace(
    'Centred on M5 screw; inner A + outer B (e.g. 30/30, 35/45 mm)</td>',
    f'Centred on M5 screw; inner A + outer B (e.g. 30/30, 35/45 mm){link_tag_en("/en/measure#3-cylinder-length")}</td>'
)
en = re.sub(
    r'(Thumbturn outer Ø28–34 mm; projection 18–28 mm</td>)',
    r'\1'[:-5] + link_tag_en("/en/measure#5-spindle") + '</td>',
    en
)
en = re.sub(
    r'(Backset 35/45/55/65 mm; PZ 72/92 mm \(UK multipoint unacquired, field check needed\)</td>)',
    r'\1'[:-5] + f' <a href="/en/measure#1-backset" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Backset &rarr;</a> <a href="/en/multipoint-locks#pz-pending-note" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">PZ Pending &rarr;</a></td>',
    en
)
en = re.sub(
    r'(Euro strike pocket depth unacquired, field check needed; deadbolt thickness 10–12 mm</td>)',
    r'\1'[:-5] + link_tag_en("/en/measure#4-faceplate") + '</td>',
    en
)
en = re.sub(
    r'(Door-to-frame clearance typically 2\.5–4\.5 mm</td>)',
    r'\1'[:-5] + link_tag_en("/en/measure#6-door-thickness") + '</td>',
    en
)

# Table 3 EN
en = en.replace(
    '≤ 1.5 N·m</td>',
    f'≤ 1.5 N·m <a href="/en/sources/src-en-12209" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Source &rarr;</a></td>'
)
en = en.replace(
    '2.0 N·m</td>',
    f'2.0 N·m{link_tag_en("/en/tedee-2022-smart-locks-compared#tedee-matrix")}</td>'
)
en = en.replace(
    '≥ 1.2 N·m (Tedee claims 1.5 N·m)</td>',
    f'≥ 1.2 N·m (Tedee claims 1.5 N·m){link_tag_en("/en/tedee-2022-smart-locks-compared#tedee-matrix")}</td>'
)
en = en.replace(
    '1.6 N·m</td>',
    f'1.6 N·m{link_tag_en("/en/tedee-2022-smart-locks-compared#tedee-matrix")}</td>'
)
en = en.replace(
    'Latch 0.3–0.6; deadbolt 0.8–1.5 N·m</td>',
    f'Latch 0.3–0.6; deadbolt 0.8–1.5 N·m{link_tag_en("/en/torque-current-estimate#empirical-benchmarks")}</td>'
)
en = en.replace(
    'Unacquired (field check needed)</td>',
    f'Unacquired (field check needed){link_tag_en("/en/torque-current-estimate#empirical-benchmarks")}</td>'
)

# Table 4 EN
en = en.replace(
    '~0.97 A</td>',
    f'~0.97 A{link_tag_en("/en/torque-current-estimate#model-calculation-table")}</td>'
)
en = en.replace(
    '~1.21 A</td>',
    f'~1.21 A{link_tag_en("/en/torque-current-estimate#model-calculation-table")}</td>'
)
en = en.replace(
    '~1.62 A</td>',
    f'~1.62 A{link_tag_en("/en/torque-current-estimate#model-calculation-table")}</td>'
)
en = en.replace(
    '~2.43 A</td>',
    f'~2.43 A{link_tag_en("/en/torque-current-estimate#model-calculation-table")}</td>'
)

# Table 5 EN
en = en.replace(
    'Mandatory August 2025 onwards</td>',
    f'Mandatory August 2025 onwards <a href="/en/retrofit-index#node-7" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Index &rarr;</a></td>'
)
en = en.replace(
    'Reporting 2026-09-11; full application 2027-12-11</td>',
    f'Reporting 2026-09-11; full application 2027-12-11 <a href="/en/retrofit-index#node-7" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Index &rarr;</a></td>'
)
en = en.replace(
    'Mandatory 2027-02-18 onwards</td>',
    f'Mandatory 2027-02-18 onwards <a href="/en/retrofit-index#node-7" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Index &rarr;</a></td>'
)
en = en.replace(
    'Standing baseline</td>',
    f'Standing baseline <a href="/en/retrofit-index#node-7" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Index &rarr;</a></td>'
)
en = en.replace(
    'Ecosystem entry prerequisite</td>',
    f'Ecosystem entry prerequisite <a href="/en/retrofit-index#node-6" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Index &rarr;</a></td>'
)
en = en.replace(
    'Voluntary standard</td>',
    f'Voluntary standard <a href="/en/retrofit-index#node-7" style="color: #2563eb; text-decoration: underline; font-size: 0.80rem; margin-left: 4px;">Index &rarr;</a></td>'
)

with open('content/pages/en/design-guide.md', 'w') as f:
    f.write(en)
print("Updated content/pages/en/design-guide.md with quick lookup links!")
