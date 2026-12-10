with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target = "const description = data.description || site.tagline[lang] || site.tagline.en;"
replacement = "const description = data.description || (site.description && site.description[lang]) || site.name;"

c = c.replace(target, replacement, 1)
with open('build.mjs', 'w', encoding='utf-8') as fp:
    fp.write(c)

print("Fixed site.description in build.mjs!")
