with open('build.mjs') as f:
    code = f.read()

idx = code.find('class="gallery-portal"')
print("Found at:", idx)
print(code[idx-50:idx+800])
