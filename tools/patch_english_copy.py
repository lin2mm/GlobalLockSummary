with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# 1. Singular/plural models
old_model_count = "${b.items.length} ${isZh ? '款' : 'models'}"
new_model_count = "${b.items.length} ${isZh ? '款' : (b.items.length === 1 ? 'model' : 'models')}"
if old_model_count in code:
    code = code.replace(old_model_count, new_model_count)
    print("Replaced model count grammar")

# 2. English warning text spacing
old_warn = """            <span>${isZh ? '⚠️ 覆盖不足，欢迎补充' : 'Coverage limited, contributions welcome'}</span>
            <span style="text-decoration: underline; font-weight: 600;">${isZh ? '反馈 →' : 'Feedback &rarr;'}</span>"""

new_warn = """            <span>${isZh ? '⚠️ 覆盖不足，欢迎补充' : 'Coverage limited, contributions welcome'}</span>
            <span style="text-decoration: underline; font-weight: 600; margin-left: 6px;">${isZh ? '反馈 →' : 'Feedback &rarr;'}</span>"""

if old_warn in code:
    code = code.replace(old_warn, new_warn)
    print("Added margin-left separation to coverage warning")

# 3. Standards in portal card
old_suben = """${!isZh && b.titleEn ? `<div class="gallery-portal-card__suben" style="font-size: 0.74rem; font-weight: 600; color: #64748b; letter-spacing: 0.02em; margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;" title="${escapeHtml(b.titleEn)}">${escapeHtml(b.titleEn)}</div>` : ''}"""
new_suben = """${!isZh && b.standards ? `<div class="gallery-portal-card__suben" style="font-size: 0.74rem; font-weight: 600; color: #64748b; letter-spacing: 0.02em; margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">Standards: ${escapeHtml(b.standards)}</div>` : ''}"""
if old_suben in code:
    code = code.replace(old_suben, new_suben)
    print("Updated English card subtitle to clean Standards: ...")

with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated build.mjs english copy rules!")
