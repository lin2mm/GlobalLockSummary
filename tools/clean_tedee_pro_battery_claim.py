import glob

# Remove "电芯不可由用户徒手快速拆换" and replace with accurate neutral phrasing
for f in glob.glob('content/pages/**/competitors-tedee-pro.md', recursive=True):
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    
    c = c.replace('，电芯不可由用户徒手快速拆换', '')
    c = c.replace(', and the battery cell cannot be replaced by hand', '')
    c = c.replace('，电芯不可由用户拆卸', '')
    
    with open(f, 'w', encoding='utf-8') as fp:
        fp.write(c)

print("Cleaned unverified Tedee battery disassembly claims!")
