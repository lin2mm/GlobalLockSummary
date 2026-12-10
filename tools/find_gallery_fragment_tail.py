with open('build.mjs') as f:
    code = f.read()

idx = code.find('function galleryFragment(')
print(code[idx+2000:idx+4500])
