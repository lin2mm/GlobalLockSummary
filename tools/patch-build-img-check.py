import re

with open('build.mjs') as f:
    code = f.read()

target = """  // Privacy guard: Ensure internal docs and downloadable raw specifications are never published
  for (const relPath of PRIVATE_PUBLISH_PATHS) {
    const target = join(OUT, relPath);
    if (existsSync(target)) {
      rmSync(target, { recursive: true, force: true });
    }
    if (existsSync(target)) {
      throw new Error(`[Privacy Guard] Failed to remove private path from build output: ${relPath}`);
    }
  }"""

replacement = """  // Privacy guard: Ensure internal docs and downloadable raw specifications are never published
  for (const relPath of PRIVATE_PUBLISH_PATHS) {
    const target = join(OUT, relPath);
    if (existsSync(target)) {
      rmSync(target, { recursive: true, force: true });
    }
    if (existsSync(target)) {
      throw new Error(`[Privacy Guard] Failed to remove private path from build output: ${relPath}`);
    }
  }

  // Image Asset Verification Guard: Ensure every referenced local image/svg exists on disk in _site
  const imgRegex = /<img[^>]+src=["']([^"']+)["']/g;
  let missingSiteImages = 0;
  for (const pagePath of pagesWritten) {
    const fullHtmlPath = join(OUT, pagePath);
    if (!existsSync(fullHtmlPath) || !pagePath.endsWith('.html')) continue;
    const htmlContent = readFileSync(fullHtmlPath, 'utf8');
    let match;
    while ((match = imgRegex.exec(htmlContent)) !== null) {
      const src = match[1];
      if (/^(https?:|data:|\/\/)/.test(src)) continue;
      const cleanSrc = src.split('#')[0].split('?')[0];
      const targetImgPath = cleanSrc.startsWith('/')
        ? join(OUT, cleanSrc.replace(/^\\//, ''))
        : resolve(dirname(fullHtmlPath), cleanSrc);
      if (!existsSync(targetImgPath)) {
        console.error(`[Image Guard Error] Page ${pagePath} references non-existent image: ${src} -> ${targetImgPath}`);
        missingSiteImages++;
      }
    }
  }
  if (missingSiteImages > 0) {
    throw new Error(`[Image Guard] Build aborted: found ${missingSiteImages} broken image references in output!`);
  }"""

if target in code:
    code = code.replace(target, replacement, 1)
    with open('build.mjs', 'w') as f:
        f.write(code)
    print("Successfully patched image check into build.mjs")
else:
    print("Target not found in build.mjs!")
