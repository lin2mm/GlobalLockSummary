import os, re

files = []
for root, dirs, files_in_dir in os.walk("_site"):
    for f in files_in_dir:
        if f.endswith(".html"):
            files.append(os.path.join(root, f))

print(f"Scanning {len(files)} pages for aria-label overriding visible text...")

overwriting_count = 0
total_links = 0
valid_appended_count = 0

for file_path in files:
    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        html = f.read()

    matches = re.finditer(r"<a\b([^>]*?)>([\s\S]*?)<\/a>", html, re.IGNORECASE)
    for m in matches:
        total_links += 1
        attrs = m.group(1)
        inner = m.group(2)

        # Check if aria-label is just "在新标签页打开" or "Opens in new tab"
        if re.search(r'\baria-label\s*=\s*["\'](在新标签页打开|Opens in new tab)["\']', attrs, re.IGNORECASE):
            overwriting_count += 1
        
        if 'visually-hidden"> (在新标签页打开)</span>' in inner or 'visually-hidden"> (Opens in new tab)</span>' in inner:
            valid_appended_count += 1

print(f"Total links scanned: {total_links}")
print(f"Overwriting aria-label links count: {overwriting_count}")
print(f"Valid visually-hidden appended links count: {valid_appended_count}")
