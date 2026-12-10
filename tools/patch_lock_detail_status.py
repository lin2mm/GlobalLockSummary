with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target = """<span class="gallery-card__status ${s.status === 'R1' ? 'gallery-card__status--r1' : 'gallery-card__status--r0'}">${escapeHtml(lang === 'zh' ? s.statusZh || s.status : s.statusEn || s.status || 'R0')}</span>"""

replacement = """<span class="gallery-card__status" style="background: #f0fdf4; color: #166534; border: 1px solid #bbf7d0; font-weight: 700; font-size: 0.72rem; padding: 2px 8px; border-radius: 4px;">${escapeHtml(lang === 'zh' ? (s.statusZh || s.status || '已核实') : (s.statusEn || s.status || 'Verified'))}</span>"""

if target in c:
    c = c.replace(target, replacement, 1)
    with open('build.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("build.mjs patched for lock-detail status!")
else:
    print("target not found")
