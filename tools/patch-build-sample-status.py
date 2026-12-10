# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

old_s_status = '<span class="gallery-card__status ${s.status === \'R1\' ? \'gallery-card__status--r1\' : \'gallery-card__status--r0\'}">${escapeHtml(s.status || \'R0\')}</span>'
new_s_status = '<span class="gallery-card__status ${s.status === \'R1\' ? \'gallery-card__status--r1\' : \'gallery-card__status--r0\'}">${escapeHtml(lang === \'zh\' ? s.statusZh || s.status : s.statusEn || s.status || \'R0\')}</span>'

assert old_s_status in text, "old_s_status not found"
text = text.replace(old_s_status, new_s_status)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("build.mjs sample status localized!")
