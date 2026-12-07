with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Replace all occurrences of `: 'models'` with proper singular/plural grammar
code = code.replace(
    "${c.items.length} ${lang === 'zh' ? '款典型型号' : 'models'}",
    "${c.items.length} ${lang === 'zh' ? '款典型型号' : (c.items.length === 1 ? 'model' : 'models')}"
)
code = code.replace(
    "${block.items.length} ${isZh ? '款实拍型号' : 'models'}",
    "${block.items.length} ${isZh ? '款实拍型号' : (block.items.length === 1 ? 'model' : 'models')}"
)
code = code.replace(
    "${block.items.length} ${isZh ? '款实物样本' : 'models'}",
    "${block.items.length} ${isZh ? '款实物样本' : (block.items.length === 1 ? 'model' : 'models')}"
)

with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated all English 'models' occurrences with correct singular/plural grammar!")
