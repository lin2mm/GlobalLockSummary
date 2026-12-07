# -*- coding: utf-8 -*-
with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

old_prop = """      additionalProperty: fam.measurements.map((m) => ({
        '@type': 'PropertyValue',
        name: t(terms.measurements, m.key, 'en'),
        value: m.typical,
      })),"""

new_prop = """      additionalProperty: fam.measurements.map((m) => ({
        '@type': 'PropertyValue',
        name: t(terms.measurements, m.key, lang),
        value: typeof m.typical === 'object' ? (m.typical[lang] || m.typical.en) : m.typical,
      })),"""

assert old_prop in text, "old_prop not found"
text = text.replace(old_prop, new_prop)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print("build.mjs schema.org additionalProperty localized!")
