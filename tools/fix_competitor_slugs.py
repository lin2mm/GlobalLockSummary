import os, glob

# 1. Update subpages in content/pages/zh and content/pages/en
subpages = [
    'nuki-smart-lock-ultra',
    'tedee-pro',
    'danalock-v3',
    'yale-linus-l2'
]

os.makedirs('content/pages/zh/competitors', exist_ok=True)
os.makedirs('content/pages/en/competitors', exist_ok=True)

for p in subpages:
    for lang in ['zh', 'en']:
        old_path = f"content/pages/{lang}/competitors-{p}.md"
        new_path = f"content/pages/{lang}/competitors/{p}.md"
        if os.path.exists(old_path):
            with open(old_path, 'r', encoding='utf-8') as fp:
                c = fp.read()
            c = c.replace(f'slug: "competitors-{p}.html"', f'slug: "competitors/{p}.html"')
            with open(new_path, 'w', encoding='utf-8') as fp:
                fp.write(c)
            os.remove(old_path)
            print(f"Moved {old_path} -> {new_path}")

print("Competitors subpages paths fixed cleanly!")
