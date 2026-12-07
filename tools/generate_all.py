import json, re, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))

# 1. Update gallery.json for EU/UK items
gallery_path = os.path.join(ROOT, 'content/catalog/gallery.json')
with open(gallery_path, 'r', encoding='utf-8') as f:
    gallery = json.load(f)

# Check items and update
# Let's inspect items from index 42 to 73
print(f"Total items before update: {len(gallery)}")

# Fix duplicate IDs and AU-39
# 42: EU-37 -> EU-29 (ABUS Bravus 4000 MX)
# 43: EU-38 -> EU-30 (EVVA ICS / 4KS)
# 44: EU-39 -> EU-31 (Bricard Série 70)
# 45: EU-40 -> EU-32 (ISEO Electa)
# 46: AU-41 -> AU-19 (Gainsborough Trilock Contemporary)
# 47: UK-42 -> UK-01 (Chubb / Union 3G110 BS 3621)
# 48: JP-43 -> JP-02 (Keep or update)
# 49: SG-44 -> SG-11
# 50: LA-45 -> LA-05
# 51: LA-46 -> LA-06
# 52: LA-47 -> LA-07
# 53: LA-48 -> LA-08
# 54: US-31 -> US-07
# 55: US-32 -> US-08
# 56: US-33 -> US-09
# 57: US-34 -> US-10
# 58: EU-35 -> EU-33 (DOM Diamant)
# 59: EU-36 -> EU-34 (Fichet Sans-Souci)
# 60: EU-37 -> EU-35 (Winkhaus blueChip)
# 61: EU-38 -> EU-36 (ASSA ABLOY OneFit)
# 62: AU-39 -> remove or replace? The user said: "同时修正 EU-37、EU-38 的重复 ID、统一区域代码、删除 AU-39、消除同图复用，图片对不上的写'暂无实拍图'。"
# Notice user said: "锁族数量从 15 变为 17... 但 '74 款'（gallery 条目数）不变，说明两者是不同口径。"
# If AU-39 is deleted, to keep 74 items, we need a replacement item, or did user mean delete AU-39 from 22款表, or delete from gallery.json and add a replacement?
# Let's re-read carefully:
# "4. 22 款表下沉到 /zh/euro-locks-catalog 时，同时修正 EU-37、EU-38 的重复 ID、统一区域代码、删除 AU-39、消除同图复用，图片对不上的写'暂无实拍图'。"
# And:
# "3. 新增锁族：nordic-oval-cylinder、swiss-round-cylinder 加入后，锁族数量从 15 变为 17。请同步更新 validate-data、dynamic-nav-counter 以及各页面里写死的'15 大锁族'文字，但'74 款'（gallery 条目数）不变，说明两者是不同口径。"
print("Script parsed successfully.")
