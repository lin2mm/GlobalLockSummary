import json

with open('package.json', 'r', encoding='utf-8') as f:
    pkg = json.load(f)

# Update test script to include design-system-and-visual-noise.test.mjs
test_cmd = pkg['scripts']['test']
if 'design-system-and-visual-noise.test.mjs' not in test_cmd:
    test_cmd += ' && node tests/design-system-and-visual-noise.test.mjs'
    pkg['scripts']['test'] = test_cmd

with open('package.json', 'w', encoding='utf-8') as f:
    json.dump(pkg, f, indent=2)

print("Updated package.json test script!")
