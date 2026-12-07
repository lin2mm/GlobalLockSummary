with open('build.mjs') as f:
    code = f.read()

idx = code.find('Image Guard')
if idx != -1:
    print(code[idx-50:idx+800])
else:
    print("Image Guard string not found directly, searching 'img'")
