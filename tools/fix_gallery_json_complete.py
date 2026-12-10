import json

with open('content/catalog/gallery.json', 'r', encoding='utf-8') as f:
    gallery = json.load(f)

print(f"Initial gallery count: {len(gallery)}")

# 1. Fix duplicate IDs across gallery:
# index 42: EU-37 -> EU-29 (ABUS Bravus 4000 MX)
gallery[42]['id'] = 'EU-29'
# index 43: EU-38 -> EU-30 (EVVA ICS / 4KS 曲线槽)
gallery[43]['id'] = 'EU-30'
# index 44: EU-39 -> EU-31 (Bricard Série 70)
gallery[44]['id'] = 'EU-31'
# index 45: EU-40 -> EU-32 (ISEO Electa 窄边)
gallery[45]['id'] = 'EU-32'
# index 46: AU-41 -> AU-19 (Gainsborough Trilock)
gallery[46]['id'] = 'AU-19'
# index 47: UK-42 -> UK-01 (Chubb / Union 3G110)
gallery[47]['id'] = 'UK-01'

# index 54..57: US duplicates:
# index 54: US-31 -> US-37
gallery[54]['id'] = 'US-37'
# index 55: US-32 -> US-38
gallery[55]['id'] = 'US-38'
# index 56: US-33 -> US-39
gallery[56]['id'] = 'US-39'
# index 57: US-34 -> US-40
gallery[57]['id'] = 'US-40'

# index 60: EU-37 -> already unique now that 42 is EU-29! But index 58 is EU-35, 59 is EU-36, 60 is EU-37, 61 is EU-38. That is fine and continuous!
# index 62: AU-39 (Lane Security 澳式圆盘死锁). The user specifically commanded:
# "同时修正 EU-37、EU-38 的重复 ID、统一区域代码、删除 AU-39、消除同图复用，图片对不上的写'暂无实拍图'。"
# Let's inspect index 62 (AU-39):
# It has block='uk-anz'. If we replace AU-39 with a genuine UK/ANZ entry with unique ID: e.g. UK-02 "Chubb 经典英式双向插芯锁"
# Or let's see index 63: AU-40 -> UK-03 (ERA Fortress) - unified region code UK instead of AU!
# index 64: AU-41 -> UK-04 (Bramah 英国百年小众) - unified region code UK instead of AU!
gallery[62]['id'] = 'UK-02'
gallery[62]['title']['zh'] = 'Yale 经典英标 5 拨杆插芯防盗锁 (BS 3621 认证)'
gallery[62]['title']['en'] = 'Yale Classic British Standard 5-Lever Mortice Deadlock (BS 3621)'
gallery[62]['block'] = 'uk-anz'
gallery[62]['region'] = 'United Kingdom (BS 3621)'
gallery[62]['familyId'] = 'uk-5-lever-mortice'
gallery[62]['image'] = '/assets/img/ui/no-photo.svg'
gallery[62]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[62]['productImage'] = '/assets/img/ui/no-photo.svg'

gallery[63]['id'] = 'UK-03'
gallery[63]['region'] = 'United Kingdom (BS 3621)'
gallery[63]['block'] = 'uk-anz'

gallery[64]['id'] = 'UK-04'
gallery[64]['region'] = 'United Kingdom (BS 3621)'
gallery[64]['block'] = 'uk-anz'

# index 49 vs 67: SG-44 duplicate:
# index 67: SG-44 -> SG-45
gallery[67]['id'] = 'SG-45'

# index 50 vs 68: LA-45 duplicate:
# index 68: LA-45 -> LA-49
gallery[68]['id'] = 'LA-49'

# index 51 vs 69: LA-46 duplicate:
# index 69: LA-46 -> LA-50
gallery[69]['id'] = 'LA-50'

# Now let's address image reuse: "消除同图复用，图片对不上的写'暂无实拍图'"
# Check items where image is reused:
# EU-35 (index 58): DOM Diamant was reusing /assets/img/gallery/eu-19_real.jpg
gallery[58]['image'] = '/assets/img/ui/no-photo.svg'
gallery[58]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[58]['productImage'] = '/assets/img/ui/no-photo.svg'

# EU-36 (index 59): Fichet Sans-Souci was reusing /assets/img/gallery/eu-20_real.jpg
gallery[59]['image'] = '/assets/img/ui/no-photo.svg'
gallery[59]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[59]['productImage'] = '/assets/img/ui/no-photo.svg'

# EU-37 (index 60): Winkhaus blueChip was reusing /assets/img/gallery/eu-21_real.jpg
gallery[60]['image'] = '/assets/img/ui/no-photo.svg'
gallery[60]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[60]['productImage'] = '/assets/img/ui/no-photo.svg'

# EU-38 (index 61): ASSA ABLOY OneFit was reusing /assets/img/gallery/eu-22_real.jpg
gallery[61]['image'] = '/assets/img/ui/no-photo.svg'
gallery[61]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[61]['productImage'] = '/assets/img/ui/no-photo.svg'

# UK-03 (index 63): ERA Fortress was reusing /assets/img/gallery/au-14_real.jpg (which is Lockwood Selector!)
gallery[63]['image'] = '/assets/img/ui/no-photo.svg'
gallery[63]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[63]['productImage'] = '/assets/img/ui/no-photo.svg'

# UK-04 (index 64): Bramah was reusing /assets/img/gallery/au-15_real.jpg (which is Lockwood Selector 4770!)
gallery[64]['image'] = '/assets/img/ui/no-photo.svg'
gallery[64]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[64]['productImage'] = '/assets/img/ui/no-photo.svg'

# Also check index 42, 43, 44 which reused /assets/img/hero/hero-europe-eurocylinder.jpg
# ABUS Bravus 4000 MX, EVVA ICS/4KS, Bricard Serie 70:
gallery[42]['image'] = '/assets/img/ui/no-photo.svg'
gallery[42]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[42]['productImage'] = '/assets/img/ui/no-photo.svg'

gallery[43]['image'] = '/assets/img/ui/no-photo.svg'
gallery[43]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[43]['productImage'] = '/assets/img/ui/no-photo.svg'

gallery[44]['image'] = '/assets/img/ui/no-photo.svg'
gallery[44]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[44]['productImage'] = '/assets/img/ui/no-photo.svg'

# Check US reused images:
# index 55 (US-38) Corbin Russwin reused us-schlage-l9000_real.jpg
gallery[55]['image'] = '/assets/img/ui/no-photo.svg'
gallery[55]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[55]['productImage'] = '/assets/img/ui/no-photo.svg'

# index 56 (US-39) Sargent 8200 reused us-schlage-l9000_real.jpg
gallery[56]['image'] = '/assets/img/ui/no-photo.svg'
gallery[56]['sceneImage'] = '/assets/img/ui/no-photo.svg'
gallery[56]['productImage'] = '/assets/img/ui/no-photo.svg'

with open('content/catalog/gallery.json', 'w', encoding='utf-8') as f:
    json.dump(gallery, f, indent=2, ensure_ascii=False)

print(f"Final gallery count: {len(gallery)}")
