# 1. Update design-guide.md
for lang, term in [("zh", "研发总入口"), ("en", "Master Engineering Portal")]:
    p = f"content/pages/{lang}/design-guide.md"
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()
    c = c.replace("第 1 步 · 研发指南", f"{term} · 研发指南" if lang == "zh" else f"{term} · Design Guide")
    c = c.replace("Step 1 · Design Guide", f"{term} · Design Guide")
    with open(p, "w", encoding="utf-8") as f:
        f.write(c)

print("Updated design guide naming to Master Engineering Portal / 研发总入口.")
