with open('build.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

old_alt = """    const alternates = LANGS
      .filter((l) => existsFor(l, slug))
      .map((l) => ({ lang: l, href: `${BASE_URL}/${dirUrl(l, slug)}`, path: dirUrl(l, slug) }));"""

new_alt = """    const alternates = LANGS
      .filter((l) => existsFor(l, slug))
      .map((l) => ({ lang: l, href: `/${dirUrl(l, slug)}`, path: dirUrl(l, slug) }));"""

assert old_alt in text, 'old_alt not found'
text = text.replace(old_alt, new_alt)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print('Updated build.mjs alternates to root-relative paths!')
