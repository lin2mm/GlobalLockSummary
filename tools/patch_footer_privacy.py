with open("src/layout.mjs", "r", encoding="utf-8") as f:
    text = f.read()

old_privacy = "${isZh ? '隐私说明：反馈内容仅用于锁型兼容分析与工程纠错；数据保留期限待定；若使用第三方表单工具则由该工具处理。' : 'Privacy Note: Feedback is used solely for lock compatibility & technical corrections. Retention period pending. Third-party forms are processed by the respective provider.'}"
new_privacy = "${isZh ? '隐私说明：反馈内容仅用于锁型兼容分析与工程纠错；数据在数据库中保留 180 天后自动脱敏轮换；若使用第三方表单工具则由该工具处理。' : 'Privacy Note: Feedback is used solely for lock compatibility & technical corrections. Data is retained for 180 days before automated rotation. Third-party forms are processed by the respective provider.'}"

if old_privacy in text:
    text = text.replace(old_privacy, new_privacy)
    with open("src/layout.mjs", "w", encoding="utf-8") as f:
        f.write(text)
    print("Updated privacyNote in src/layout.mjs successfully!")
else:
    print("WARNING: old_privacy string not found!")
