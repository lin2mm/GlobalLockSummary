def add_csv_to_pages(file_path, is_zh=True):
    with open(file_path, 'r', encoding='utf-8') as fp:
        c = fp.read()

    target_zh = '<a href="/data/catalog.json"'
    if target_zh in c and '/data/catalog.csv' not in c:
        if is_zh:
            c = c.replace('<a href="/data/catalog.json">catalog.json</a>', '<a href="/data/catalog.json">catalog.json</a> · <a href="/data/catalog.csv">catalog.csv</a>')
        else:
            c = c.replace('<a href="/data/catalog.json">catalog.json</a>', '<a href="/data/catalog.json">catalog.json</a> &middot; <a href="/data/catalog.csv">catalog.csv</a>')
        with open(file_path, 'w', encoding='utf-8') as fp:
            fp.write(c)
        print(f"Updated {file_path}")

# Check index pages
add_csv_to_pages('content/pages/zh/index.md', is_zh=True)
add_csv_to_pages('content/pages/en/index.md', is_zh=False)
