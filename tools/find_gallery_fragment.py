with open('build.mjs') as f:
    code = f.read()

idx = code.find('function galleryFragment(')
print(code[idx:idx+2500])
