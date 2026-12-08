import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

function walk(dir) {
  let files = [];
  for (const f of fs.readdirSync(dir)) {
    const full = path.join(dir, f);
    if (fs.statSync(full).isDirectory()) files.push(...walk(full));
    else files.push(full);
  }
  return files;
}

test('P0-3: Image integrity fixture - verify all <img> src exist on disk', () => {
  const htmlFiles = walk('_site').filter(f => f.endsWith('.html'));
  assert.ok(htmlFiles.length > 50, 'Must have built site HTML files');

  let brokenImages = [];
  let totalImages = 0;

  for (const f of htmlFiles) {
    const content = fs.readFileSync(f, 'utf8');
    const imgMatches = content.matchAll(/<img[^>]+src=["\x27]([^"\x27]+)["\x27]/gi);
    for (const m of imgMatches) {
      totalImages++;
      let src = m[1];
      if (src.startsWith('http://') || src.startsWith('https://') || src.startsWith('data:')) continue;
      src = src.split('?')[0].split('#')[0];
      let resolved;
      if (src.startsWith('/')) {
        resolved = path.join('_site', src.slice(1));
      } else {
        resolved = path.resolve(path.dirname(f), src);
      }
      if (!fs.existsSync(resolved)) {
        brokenImages.push({ html: f, src, resolved });
      }
    }
  }

  assert.equal(brokenImages.length, 0, `Found ${brokenImages.length} broken local image references: ${JSON.stringify(brokenImages.slice(0, 5))}`);
  console.log(`✓ P0-3 Image integrity test passed: ${totalImages} image tags across ${htmlFiles.length} pages verified with zero broken files.`);
});
