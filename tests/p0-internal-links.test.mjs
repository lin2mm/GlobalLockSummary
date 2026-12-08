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

test('P0-4: Internal links normalization and target existence verification', () => {
  const htmlFiles = walk('_site').filter(f => f.endsWith('.html'));
  assert.ok(htmlFiles.length > 50, 'Must have built site HTML files');

  let brokenLinks = [];
  let totalLinks = 0;

  for (const f of htmlFiles) {
    const content = fs.readFileSync(f, 'utf8');
    const linkMatches = content.matchAll(/<a[^>]+href=["\x27]([^"\x27]+)["\x27]/gi);
    for (const m of linkMatches) {
      totalLinks++;
      let href = m[1];
      if (href.startsWith('http://') || href.startsWith('https://') || href.startsWith('mailto:') || href.startsWith('javascript:') || href.startsWith('#')) continue;
      href = href.split('?')[0].split('#')[0];
      if (!href) continue;

      let target;
      if (href.startsWith('/')) {
        target = path.join('_site', href.slice(1));
      } else {
        target = path.resolve(path.dirname(f), href);
      }

      let exists = false;
      if (fs.existsSync(target)) {
        if (fs.statSync(target).isDirectory()) {
          if (fs.existsSync(path.join(target, 'index.html'))) exists = true;
        } else {
          exists = true;
        }
      } else if (fs.existsSync(target + '.html')) {
        exists = true;
      }

      if (!exists) {
        brokenLinks.push({ file: f, href, target });
      }
    }
  }

  assert.equal(brokenLinks.length, 0, `Found ${brokenLinks.length} broken internal links: ${JSON.stringify(brokenLinks.slice(0, 5))}`);
  console.log(`✓ P0-4 Internal links verified: ${totalLinks} internal links resolved cleanly with zero broken destinations.`);
});
