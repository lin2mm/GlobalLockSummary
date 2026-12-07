with open('content/pages/en/euro-locks-catalog.md', 'r', encoding='utf-8') as f:
    c = f.read()

target = "Items lacking direct photos are clearly designated as No photo available."
replacement = """Items lacking direct photos are clearly designated as No photo available. <b>[Scope & Alignment Note]</b>: The homepage highlights 16 core Continental European mortise profiles (EU-19 through EU-34); this sub-page expands across 22 verified physical items by also including British and Nordic cross-channel variants (multi-point, 5-lever mortise, and Scandinavian rim cylinders)."""

if target in c:
    c = c.replace(target, replacement)
    with open('content/pages/en/euro-locks-catalog.md', 'w', encoding='utf-8') as f:
        f.write(c)
    print("Updated en/euro-locks-catalog.md with 16 vs 22 scope explanation!")
else:
    print("target not found")
