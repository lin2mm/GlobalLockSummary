import fs from 'node:fs';
import path from 'node:path';

function walk(dir) {
  let files = [];
  if (!fs.existsSync(dir)) return files;
  for (const f of fs.readdirSync(dir)) {
    const full = path.join(dir, f);
    if (fs.statSync(full).isDirectory()) files.push(...walk(full));
    else files.push(full);
  }
  return files;
}

export function auditImages(siteDir = '_site') {
  const htmlFiles = walk(siteDir).filter(f => f.endsWith('.html'));
  let missingFiles = [];
  let emptyAlt = [];
  let totalImgTags = 0;

  for (const f of htmlFiles) {
    const content = fs.readFileSync(f, 'utf8');
    const imgMatches = content.matchAll(/<img\b([^>]*)>/gi);
    for (const m of imgMatches) {
      totalImgTags++;
      const tagAttrs = m[1];

      // Extract src
      const srcMatch = tagAttrs.match(/src=["\x27]([^"\x27]+)["\x27]/i);
      const src = srcMatch ? srcMatch[1] : '';

      // Extract alt
      const altMatch = tagAttrs.match(/alt=["\x27]([^"\x27]*)["\x27]/i);
      const alt = altMatch ? altMatch[1].trim() : null;

      if (!alt) {
        emptyAlt.push({ file: f, src, tag: m[0] });
      }

      if (src && !src.startsWith('http://') && !src.startsWith('https://') && !src.startsWith('data:')) {
        const cleanSrc = src.split('?')[0].split('#')[0];
        let resolved;
        if (cleanSrc.startsWith('/')) {
          resolved = path.join(siteDir, cleanSrc.slice(1));
        } else {
          resolved = path.resolve(path.dirname(f), cleanSrc);
        }
        if (!fs.existsSync(resolved)) {
          missingFiles.push({ file: f, src, resolved });
        }
      }
    }
  }

  return { totalImgTags, missingFiles, emptyAlt, pagesCount: htmlFiles.length };
}

// CLI run
if (process.argv[1].endsWith('check_images.mjs')) {
  const result = auditImages();
  console.log(`Image Audit: checked ${result.totalImgTags} <img> tags across ${result.pagesCount} pages.`);
  console.log(`Missing file errors: ${result.missingFiles.length}`);
  console.log(`Empty/missing alt errors: ${result.emptyAlt.length}`);

  if (result.missingFiles.length > 0 || result.emptyAlt.length > 0) {
    if (result.missingFiles.length > 0) {
      console.error('Missing image files sample:', result.missingFiles.slice(0, 5));
    }
    if (result.emptyAlt.length > 0) {
      console.error('Empty alt tags sample:', result.emptyAlt.slice(0, 5));
    }
    process.exit(1);
  }
  console.log('✓ All images exist on disk and possess non-empty alt text attributes.');
}
