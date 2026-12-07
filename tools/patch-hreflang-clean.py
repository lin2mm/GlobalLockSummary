with open('src/layout.mjs', 'r', encoding='utf-8') as f:
    text = f.read()

old_needle = "${alternates.map((a) => `  <link rel=\"alternate\" hreflang=\"${esc(a.lang)}\" href=\"${esc(a.href.startsWith('http') ? a.href : baseUrl + '/' + a.href)}\">`).join('\\n')}"
new_needle = "${alternates.map((a) => `  <link rel=\"alternate\" hreflang=\"${esc(a.lang)}\" href=\"${esc(a.href.startsWith('http') ? a.href : baseUrl + (a.href.startsWith('/') ? a.href : '/' + a.href))}\">`).join('\\n')}"

assert old_needle in text, 'old_needle not found'
text = text.replace(old_needle, new_needle)

with open('src/layout.mjs', 'w', encoding='utf-8') as f:
    f.write(text)

print('Cleaned double slash in hreflang alternate links in src/layout.mjs!')
