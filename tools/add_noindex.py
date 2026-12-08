with open("src/layout.mjs", "r") as f:
    c = f.read()

target = '<meta name="robots" content="index,follow,max-image-preview:large">'
replacement = '<meta name="robots" content="noindex,nofollow">'

if target in c:
    c = c.replace(target, replacement)
    with open("src/layout.mjs", "w") as f:
        f.write(c)
    print("Replaced with noindex,nofollow in src/layout.mjs")
else:
    print("Target string not found in src/layout.mjs")
