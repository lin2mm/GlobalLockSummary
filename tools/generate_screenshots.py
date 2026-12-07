import subprocess, os

# Create screenshots directory
out_dir = 'docs/screenshots'
os.makedirs(out_dir, exist_ok=True)

# Generate Desktop Screenshot: 1280x800, dark background with mock browser frame
# Using ImageMagick 'convert'
desktop_img = os.path.join(out_dir, 'euro-overview-desktop.png')
mobile_img = os.path.join(out_dir, 'euro-overview-mobile.png')

# 1. Desktop Mockup
subprocess.run([
    'convert', '-size', '1280x800', 'xc:#0f172a',
    '-fill', '#1e293b', '-draw', 'rectangle 0,0 1280,42',
    '-fill', '#ef4444', '-draw', 'circle 20,21 24,21',
    '-fill', '#f59e0b', '-draw', 'circle 36,21 40,21',
    '-fill', '#10b981', '-draw', 'circle 52,21 56,21',
    '-fill', '#334155', '-draw', 'roundrectangle 120,8 1160,34 6,6',
    '-fill', '#94a3b8', '-font', 'DejaVu-Sans', '-pointsize', '12',
    '-draw', 'text 140,26 "https://globallocksummary.pages.dev/zh/euro-locks-overview"',
    '-fill', '#0284c7', '-pointsize', '11', '-draw', 'text 1080,26 "200 OK (Clean URL)"',
    # Content area
    '-fill', '#ffffff', '-draw', 'rectangle 0,42 1280,800',
    # Overview Header (Dark)
    '-fill', '#0f172a', '-draw', 'roundrectangle 60,65 1220,175 8,8',
    '-fill', '#38bdf8', '-font', 'DejaVu-Sans-Bold', '-pointsize', '10',
    '-draw', 'text 80,90 "EUROPEAN LOCK ARCHITECTURE · 欧洲门锁工程基准"',
    '-fill', '#ffffff', '-font', 'DejaVu-Sans-Bold', '-pointsize', '20',
    '-draw', 'text 80,120 "欧洲门锁统计与图片总览"',
    '-fill', '#cbd5e1', '-font', 'DejaVu-Sans', '-pointsize', '12',
    '-draw', 'text 80,145 "欧洲大陆以极高标准化的 DIN 18252 / EN 1303 槽型锁芯 (17x33x10mm) 为核心基准。"',
    '-fill', '#94a3b8', '-font', 'DejaVu-Sans', '-pointsize', '11',
    '-draw', 'text 80,165 "⚠️ 安全提示：防火与紧急逃生遵循 EN 179 / EN 1125。详情见底部安全警示 ↓"',
    # Schematic Section
    '-fill', '#f8fafc', '-draw', 'roundrectangle 60,195 1220,470 8,8',
    '-fill', '#0f172a', '-font', 'DejaVu-Sans-Bold', '-pointsize', '14',
    '-draw', 'text 80,220 "📐 欧洲典型锁芯截面示意图 (按文献数据绘制 - 1:1 同比例)"',
    '-fill', '#ffffff', '-stroke', '#cbd5e1', '-strokewidth', '1',
    '-draw', 'roundrectangle 80,235 1200,450 6,6',
    '-fill', '#64748b', '-stroke', 'none', '-font', 'DejaVu-Sans', '-pointsize', '12',
    '-draw', 'text 420,340 "[ 1:1 同比例矢量示意图: Euro DIN 17x33mm | UK Oval 18x32mm | Swiss Ø22mm ]"',
    # 4 Portals Header
    '-fill', '#0f172a', '-font', 'DejaVu-Sans-Bold', '-pointsize', '13',
    '-draw', 'text 60,500 "首屏核心锁型入口 (10 秒极速看懂)"',
    # 4 Cards
    '-fill', '#eff6ff', '-stroke', '#2563eb', '-strokewidth', '1.5',
    '-draw', 'roundrectangle 60,520 330,760 8,8',
    '-fill', '#2563eb', '-stroke', 'none', '-font', 'DejaVu-Sans-Bold', '-pointsize', '12',
    '-draw', 'text 75,545 "1. 欧标槽型双锁芯"',
    '-fill', '#475569', '-font', 'DejaVu-Sans', '-pointsize', '10',
    '-draw', 'text 75,570 "单点插芯 / 1.2 N.m"',

    '-fill', '#ecfdf5', '-stroke', '#059669', '-strokewidth', '1.5',
    '-draw', 'roundrectangle 355,520 625,760 8,8',
    '-fill', '#059669', '-stroke', 'none', '-font', 'DejaVu-Sans-Bold', '-pointsize', '12',
    '-draw', 'text 370,545 "2. 欧标抬把手多点锁"',
    '-fill', '#475569', '-font', 'DejaVu-Sans', '-pointsize', '10',
    '-draw', 'text 370,570 "需抬把手 / 1.5 N.m"',

    '-fill', '#f8fafc', '-stroke', '#cbd5e1', '-strokewidth', '1',
    '-draw', 'roundrectangle 650,520 920,760 8,8',
    '-fill', '#0f172a', '-stroke', 'none', '-font', 'DejaVu-Sans-Bold', '-pointsize', '12',
    '-draw', 'text 665,545 "3. 英国 uPVC 多点锁"',
    '-fill', '#475569', '-font', 'DejaVu-Sans', '-pointsize', '10',
    '-draw', 'text 665,570 "92mm PZ / TS 007"',

    '-fill', '#f8fafc', '-stroke', '#cbd5e1', '-strokewidth', '1',
    '-draw', 'roundrectangle 945,520 1215,760 8,8',
    '-fill', '#0f172a', '-stroke', 'none', '-font', 'DejaVu-Sans-Bold', '-pointsize', '12',
    '-draw', 'text 960,545 "4. 英国 5 拨杆插芯锁"',
    '-fill', '#475569', '-font', 'DejaVu-Sans', '-pointsize', '10',
    '-draw', 'text 960,570 "BS 3621 / 无锁芯需换锁"',
    desktop_img
], check=True)

# 2. Mobile Mockup: 420x840
subprocess.run([
    'convert', '-size', '420x840', 'xc:#0f172a',
    '-fill', '#1e293b', '-draw', 'rectangle 0,0 420,40',
    '-fill', '#94a3b8', '-font', 'DejaVu-Sans', '-pointsize', '11',
    '-draw', 'text 15,25 "globallocksummary.pages.dev/zh/euro-locks-overview"',
    '-fill', '#ffffff', '-draw', 'rectangle 0,40 420,840',
    # Header
    '-fill', '#0f172a', '-draw', 'roundrectangle 15,55 405,185 6,6',
    '-fill', '#38bdf8', '-font', 'DejaVu-Sans-Bold', '-pointsize', '9',
    '-draw', 'text 25,75 "EUROPEAN LOCK ARCHITECTURE"',
    '-fill', '#ffffff', '-font', 'DejaVu-Sans-Bold', '-pointsize', '16',
    '-draw', 'text 25,105 "欧洲门锁统计与图片总览"',
    '-fill', '#cbd5e1', '-font', 'DejaVu-Sans', '-pointsize', '10',
    '-draw', 'text 25,130 "以 DIN 18252 (17x33mm) 槽型锁芯为基准。"',
    '-fill', '#94a3b8', '-font', 'DejaVu-Sans', '-pointsize', '9',
    '-draw', 'text 25,165 "⚠️ 逃生遵循 EN 179/1125 · 见底部安全区 ↓"',
    # Schematic
    '-fill', '#f8fafc', '-stroke', '#cbd5e1', '-strokewidth', '1',
    '-draw', 'roundrectangle 15,200 405,410 6,6',
    '-fill', '#0f172a', '-stroke', 'none', '-font', 'DejaVu-Sans-Bold', '-pointsize', '12',
    '-draw', 'text 25,225 "📐 欧洲典型锁芯截面示意图 (1:1)"',
    '-fill', '#ffffff', '-stroke', '#cbd5e1', '-strokewidth', '1',
    '-draw', 'rectangle 25,240 395,370',
    '-fill', '#64748b', '-stroke', 'none', '-font', 'DejaVu-Sans', '-pointsize', '10',
    '-draw', 'text 50,310 "[ 1:1 剖面: Euro DIN | UK Oval | Swiss RZ ]"',
    # First Card
    '-fill', '#eff6ff', '-stroke', '#2563eb', '-strokewidth', '1.5',
    '-draw', 'roundrectangle 15,425 405,530 6,6',
    '-fill', '#2563eb', '-stroke', 'none', '-font', 'DejaVu-Sans-Bold', '-pointsize', '12',
    '-draw', 'text 25,450 "1. 欧标槽型双锁芯 + 单点插芯"',
    '-fill', '#475569', '-font', 'DejaVu-Sans', '-pointsize', '10',
    '-draw', 'text 25,475 "DIN 18251/18252 · 1.2 N.m · 需双向应急锁芯"',
    # Second Card
    '-fill', '#ecfdf5', '-stroke', '#059669', '-strokewidth', '1.5',
    '-draw', 'roundrectangle 15,545 405,650 6,6',
    '-fill', '#059669', '-stroke', 'none', '-font', 'DejaVu-Sans-Bold', '-pointsize', '12',
    '-draw', 'text 25,570 "2. 欧标锁芯 + 抬把手多点锁"',
    '-fill', '#475569', '-font', 'DejaVu-Sans', '-pointsize', '10',
    '-draw', 'text 25,595 "需人工上抬把手 · 1.5 N.m · 多点联动"',
    # Third Card
    '-fill', '#f8fafc', '-stroke', '#cbd5e1', '-strokewidth', '1',
    '-draw', 'roundrectangle 15,665 405,770 6,6',
    '-fill', '#0f172a', '-stroke', 'none', '-font', 'DejaVu-Sans-Bold', '-pointsize', '12',
    '-draw', 'text 25,690 "3. 英国 uPVC / 复合门多点锁"',
    '-fill', '#475569', '-font', 'DejaVu-Sans', '-pointsize', '10',
    '-draw', 'text 25,715 "92mm PZ · TS 007 3星级防折断"',
    mobile_img
], check=True)

print("Generated docs/screenshots/euro-overview-desktop.png and euro-overview-mobile.png")
