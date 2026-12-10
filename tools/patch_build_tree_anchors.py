with open('build.mjs', 'r', encoding='utf-8') as f:
    c = f.read()

import re
# Check if build.mjs generates node-X-Y
c = re.sub(r'node-([0-9]+)-([0-9]+)', r's\1-\2', c)
c = re.sub(r'node-([0-9]+)', r's\1', c)

with open('build.mjs', 'w', encoding='utf-8') as f:
    f.write(c)

print("Updated tree anchor generation in build.mjs!")
