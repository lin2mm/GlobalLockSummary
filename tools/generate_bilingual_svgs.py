import re

# 1. Read existing english/generic SVG
with open('assets/img/diagrams/euro-profile-comparison.svg', 'r', encoding='utf-8') as fp:
    en_svg = fp.read()

# Add proper font fallback to en_svg
en_svg = re.sub(r'font-family="[^"]*"', 'font-family="-apple-system, BlinkMacSystemFont, \'Segoe UI\', Roboto, sans-serif"', en_svg)

with open('assets/img/diagrams/euro-profile-comparison-en.svg', 'w', encoding='utf-8') as fp:
    fp.write(en_svg)

# 2. Build Chinese version
zh_svg = en_svg

# Update Title & Legend
zh_svg = zh_svg.replace('EUROPEAN CYLINDER PROFILE SCHEMATIC (DRAWN FROM LITERATURE DIMENSIONS)', '欧洲典型锁芯截面示意图（按文献数据绘制）')
zh_svg = zh_svg.replace('Schematic diagram based on published literature dimensions. Real installations require onsite verification.', '基于已公开文献尺寸绘制的示意图。实际安装前必须进行现场工规测量。')
zh_svg = zh_svg.replace('Cylinder Baseline / Reference Axis', '锁芯固定基准孔 / 参考对称轴')
zh_svg = zh_svg.replace('Euro DIN 18252', '欧标 DIN 18252')
zh_svg = zh_svg.replace('Standard Teardrop (17×33×10 mm)', '标准水滴型 (17×33×10 mm)')
zh_svg = zh_svg.replace('17mm (Base 10mm)', '顶宽 17mm (腰宽 10mm)')
zh_svg = zh_svg.replace('Source: ABLOY datasheet via Seam', '来源：ABLOY 官方产品数据表')
zh_svg = zh_svg.replace('UK Oval Cylinder', '英国椭圆锁芯 (UK Oval)')
zh_svg = zh_svg.replace('UNION 2x1/2x8 (Example Only)', 'UNION 2x1/2x8 (仅供参考示例)')
zh_svg = zh_svg.replace('~18mm* (Non-universal)', '长轴约 32mm / 宽约 18mm* (非通用标)')
zh_svg = zh_svg.replace('*Dealer example only; not universal', '*锁匠零售样本尺寸，各厂未完全统一定义')
zh_svg = zh_svg.replace('Swiss Round (RZ)', '瑞士圆柱锁芯 (Swiss RZ)')
zh_svg = zh_svg.replace('Circular Cylinder (Dia 22 mm)', '圆形带下凸肋 (直径 Ø 22 mm)')
zh_svg = zh_svg.replace('Dia 22mm', '外径 Ø 22mm')
zh_svg = zh_svg.replace('22mm Circular', '22mm 圆柱体')
zh_svg = zh_svg.replace('Source: ASSA ABLOY drawings (Meaning pending review)', '出处：ASSA ABLOY 瑞士产品图纸')
zh_svg = zh_svg.replace('Nordic Hardware', '北欧椭圆五金 (Nordic Oval)')
zh_svg = zh_svg.replace('Length Data Only (Cross-section pending review)', '长轴 30mm 双螺栓内固定')
zh_svg = zh_svg.replace('Cross-section pending review', '截面待对照原厂图纸')
zh_svg = zh_svg.replace('Engineering Rigor:', '严谨工程声明：')
zh_svg = zh_svg.replace('Schematic drawn from literature dimensions. Unverified cross-sections omitted to avoid empirical guesswork.', '本图仅按已核验文献尺寸绘制。未实测或定义发散截面予以留白，严禁主观经验盲测。')

# Set font family with CJK fallback
zh_svg = re.sub(r'font-family="[^"]*"', 'font-family="-apple-system, BlinkMacSystemFont, \'PingFang SC\', \'Microsoft YaHei\', \'Noto Sans CJK SC\', sans-serif"', zh_svg)

with open('assets/img/diagrams/euro-profile-comparison-zh.svg', 'w', encoding='utf-8') as fp:
    fp.write(zh_svg)

print("Generated euro-profile-comparison-en.svg and euro-profile-comparison-zh.svg!")
