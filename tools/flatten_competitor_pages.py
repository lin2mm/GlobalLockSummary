import os, glob

# Flatten content/pages/{zh,en}/competitors/*.md into content/pages/{zh,en}/competitors-*.md
subpages = [
    'nuki-smart-lock-ultra',
    'tedee-pro',
    'danalock-v3',
    'yale-linus-l2'
]

for p in subpages:
    for lang in ['zh', 'en']:
        src = f"content/pages/{lang}/competitors/{p}.md"
        dst = f"content/pages/{lang}/competitors-{p}.md"
        if os.path.exists(src):
            with open(src, 'r', encoding='utf-8') as fp:
                c = fp.read()
            c = c.replace(f'slug: "competitors/{p}.html"', f'slug: "competitors-{p}.html"')
            with open(dst, 'w', encoding='utf-8') as fp:
                fp.write(c)
            os.remove(src)
            print(f"Flattened {src} -> {dst}")
        if os.path.exists(f"content/pages/{lang}/competitors"):
            try:
                os.rmdir(f"content/pages/{lang}/competitors")
            except:
                pass

# Also update links in content/pages/{zh,en}/competitors.md
for lang in ['zh', 'en']:
    comp_file = f"content/pages/{lang}/competitors.md"
    if os.path.exists(comp_file):
        with open(comp_file, 'r', encoding='utf-8') as fp:
            c = fp.read()
        for p in subpages:
            c = c.replace(f"/{lang}/competitors/{p}", f"/{lang}/competitors-{p}.html")
        with open(comp_file, 'w', encoding='utf-8') as fp:
            fp.write(c)
        print(f"Updated links in {comp_file}")

