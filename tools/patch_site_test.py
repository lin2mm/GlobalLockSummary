with open('tests/site.test.mjs', 'r', encoding='utf-8') as f:
    code = f.read()

# Let's inspect link and anchor integrity in tests/site.test.mjs:
# for (const m of html.matchAll(/(?:href|src)="([^"#]+)(?:#[^"]*)?"/g)) {
#   const url = m[1];
#   if (/^(https?:|mailto:|data:|javascript:)/.test(url)) continue;
#   const target = normalize(join(dirname(file), url));
#   if (!existsSync(target)) broken.push(`${rel} -> ${url}`);
# }
# Notice: If a link is `/zh/adapters` without `.html`, on the local file system
# join(dirname(file), url) produces e.g. `/home/user/GlobalLockSummary/_site/zh/adapters`,
# which is NOT a file unless it checks `target + '.html'` or `target/index.html`!
# On Cloudflare Pages or static web servers with Pretty URLs, `/zh/adapters` resolves to `/zh/adapters.html`!
# But in `tests/site.test.mjs`, it tests `existsSync(target)` directly!
# If we update tests/site.test.mjs so that it checks:
# if (!existsSync(target) && !existsSync(target + '.html') && !existsSync(join(target, 'index.html'))) broken.push(...)
# That allows pretty URLs to resolve properly against the generated static files!

old_check = """    const target = normalize(join(dirname(file), url));
    if (!existsSync(target)) broken.push(`${rel} -> ${url}`);"""

new_check = """    const target = normalize(join(dirname(file), url));
    const exists = existsSync(target) || existsSync(target + '.html') || existsSync(join(target, 'index.html'));
    if (!exists) broken.push(`${rel} -> ${url}`);"""

if old_check in code:
    code = code.replace(old_check, new_check)
    with open('tests/site.test.mjs', 'w', encoding='utf-8') as f:
        f.write(code)
    print("Updated tests/site.test.mjs to support pretty URLs")
else:
    print("Target line in tests/site.test.mjs not found!")
