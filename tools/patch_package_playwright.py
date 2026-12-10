import json

with open('package.json', 'r', encoding='utf-8') as f:
    pkg = json.load(f)

if 'devDependencies' not in pkg:
    pkg['devDependencies'] = {}

pkg['devDependencies']['playwright'] = '^1.48.0'

with open('package.json', 'w', encoding='utf-8') as f:
    json.dump(pkg, f, indent=2)

print("Added playwright to devDependencies in package.json!")
