with open('tests/dynamic-nav-counter.test.mjs', 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace("`锁型总览 (${gallery.length})`", "`锁型图库 (${gallery.length})`")
c = c.replace("`工程实录 (${cases.length})`", "`现场实录 (${cases.length})`")

with open('tests/dynamic-nav-counter.test.mjs', 'w', encoding='utf-8') as f:
    f.write(c)

print("Updated tests/dynamic-nav-counter.test.mjs assertion strings!")
