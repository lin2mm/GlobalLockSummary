def to_pretty(url_or_path):
    # e.g. /zh/index.html -> /zh/
    # e.g. /en/index.html -> /en/
    # e.g. zh/index.html -> zh/
    # e.g. /zh/euro-locks-overview.html -> /zh/euro-locks-overview
    # e.g. /locks/euro-cylinder-mortise.html -> /locks/euro-cylinder-mortise
    # e.g. https://globallocksummary.pages.dev/zh/euro-locks-overview.html -> https://globallocksummary.pages.dev/zh/euro-locks-overview
    import re
    # If ends with /index.html:
    res = re.sub(r'(/|^)index\.html$', r'\1', url_or_path)
    # If ends with .html:
    res = re.sub(r'\.html$', '', res)
    return res

test_cases = [
    ('/zh/index.html', '/zh/'),
    ('zh/index.html', 'zh/'),
    ('/index.html', '/'),
    ('index.html', ''),
    ('/zh/euro-locks-overview.html', '/zh/euro-locks-overview'),
    ('/en/categories/na.html', '/en/categories/na'),
    ('/data/catalog.json', '/data/catalog.json'),
    ('/assets/img/hero.jpg', '/assets/img/hero.jpg'),
    ('https://globallocksummary.pages.dev/zh/euro-locks-overview.html', 'https://globallocksummary.pages.dev/zh/euro-locks-overview'),
    ('https://globallocksummary.pages.dev/zh/index.html', 'https://globallocksummary.pages.dev/zh/'),
]

for orig, exp in test_cases:
    out = to_pretty(orig)
    assert out == exp, f"Failed for {orig}: got {out}, expected {exp}"
print("All pretty regex tests passed!")
