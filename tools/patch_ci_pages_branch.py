with open('.github/workflows/pages.yml', 'r', encoding='utf-8') as f:
    c = f.read()

# Only deploy to GitHub Pages on main branch, not on arena working branches to prevent leaks
old_on = """on:
  push:
    branches: [main, arena/01a0a966-globallocksummary]
  workflow_dispatch:"""

new_on = """on:
  push:
    branches: [main]
  workflow_dispatch:"""

if old_on in c:
    c = c.replace(old_on, new_on)
    with open('.github/workflows/pages.yml', 'w', encoding='utf-8') as f:
        f.write(c)
    print("Patched pages.yml to restrict GitHub Pages push trigger to main only!")
else:
    print("Trigger block not matched exactly, checking...")
