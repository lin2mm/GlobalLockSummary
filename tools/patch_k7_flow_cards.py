import re

# Update 7-step block on zh and en homepages with strict blue family shading and [当前重点] badges on step 0, 1, 3
for lang, is_zh in [("zh", True), ("en", False)]:
    p = f"content/pages/{lang}/index.md"
    with open(p, "r", encoding="utf-8") as f:
        c = f.read()

    # Step 0, 1, 3 badge
    badge_zh = '<span style="display:inline-block; margin-left:8px; padding:2px 6px; font-size:11px; background:#1e3a8a; color:#ffffff; border-radius:4px; font-weight:600;">当前重点</span>'
    badge_en = '<span style="display:inline-block; margin-left:8px; padding:2px 6px; font-size:11px; background:#1e3a8a; color:#ffffff; border-radius:4px; font-weight:600;">Core Focus</span>'
    b = badge_zh if is_zh else badge_en

    # Patch headings
    if "当前重点" not in c and "Core Focus" not in c:
        if is_zh:
            c = c.replace("步骤 0 ·", f"步骤 0 {b} ·")
            c = c.replace("步骤 1 ·", f"步骤 1 {b} ·")
            c = c.replace("步骤 3 ·", f"步骤 3 {b} ·")
        else:
            c = c.replace("Step 0 ·", f"Step 0 {b} ·")
            c = c.replace("Step 1 ·", f"Step 1 {b} ·")
            c = c.replace("Step 3 ·", f"Step 3 {b} ·")

        with open(p, "w", encoding="utf-8") as f:
            f.write(c)

print("Updated 7-step loop cards with engineering blue badges.")
