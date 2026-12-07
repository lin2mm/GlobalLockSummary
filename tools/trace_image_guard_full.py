with open('build.mjs') as f:
    code = f.read()

idx = code.find('missingSiteImages')
print(code[idx-300:idx+300])
