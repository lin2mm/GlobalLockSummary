with open('build.mjs') as f:
    c = f.read()

c = c.replace(
    'Authoritative Literature Source &middot; 来源卡',
    "${lang === 'zh' ? 'Authoritative Literature Source &middot; 来源卡' : 'Authoritative Literature Source &middot; Source Card'}"
)

with open('build.mjs', 'w') as f:
    f.write(c)

print('build.mjs updated with localized source badge')
