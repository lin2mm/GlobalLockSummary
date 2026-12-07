# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

old_gtm = "<p>${escapeHtml(s.gtmNotes)}</p>"
new_gtm = "<p>${escapeHtml(lang === 'zh' ? s.gtmNotes : (s.gtmNotesEn || s.gtmNotes))}</p>"
assert old_gtm in text, "old_gtm not found"
text = text.replace(old_gtm, new_gtm)

old_pt = "${escapeHtml(s.physicalTest)}"
new_pt = "${escapeHtml(lang === 'zh' ? s.physicalTest : (s.physicalTestEn || s.physicalTest))}"
assert old_pt in text, "old_pt not found"
text = text.replace(old_pt, new_pt)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("build.mjs gtmNotes & physicalTest localized!")
