import re
import glob

# Replace node-X-Y with sX-Y in markdown and build files
files = glob.glob('content/**/*.md', recursive=True) + glob.glob('content/**/*.json', recursive=True)

count = 0
for p in files:
    with open(p, 'r', encoding='utf-8') as f:
        c = f.read()
    orig = c
    c = re.sub(r'#node-([0-9]+)-([0-9]+)', r'#s\1-\2', c)
    c = re.sub(r'#node-([0-9]+)', r'#s\1', c)
    c = re.sub(r'id="node-([0-9]+)-([0-9]+)"', r'id="s\1-\2"', c)
    c = re.sub(r'id="node-([0-9]+)"', r'id="s\1"', c)
    if c != orig:
        with open(p, 'w', encoding='utf-8') as f:
            f.write(c)
        count += 1
        print("Updated anchors in:", p)

print(f"Updated tree anchors across {count} files!")
