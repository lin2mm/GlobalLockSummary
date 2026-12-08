import test from 'node:test';
import assert from 'node:assert/strict';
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

export function checkNoHtmlInternalLinks(siteDir = '_site') {
  const htmlFiles = walk(siteDir).filter(f => f.endsWith('.html'));
  let htmlLinkCount = 0;
  let samples = [];

  for (const f of htmlFiles) {
    const content = fs.readFileSync(f, 'utf8');
    const matches = content.matchAll(/<(a|link)\b([^>]*)>/gi);
    for (const m of matches) {
      const attrs = m[2];
      const hrefMatch = attrs.match(/href=["\x27]([^"\x27]+)["\x27]/i);
      if (!hrefMatch) continue;
      const href = hrefMatch[1];
      if (href.startsWith('http://') || href.startsWith('https://') || href.startsWith('//') || href.startsWith('#') || href.startsWith('mailto:')) continue;
      if (href.includes('.html')) {
        htmlLinkCount++;
        samples.push({ file: f, href, tag: m[0] });
      }
    }
  }

  return { htmlLinkCount, samples, pagesCount: htmlFiles.length };
}

test('P0-4b: Internal links must never carry .html extension in _site', () => {
  const result = checkNoHtmlInternalLinks('_site');
  assert.equal(result.htmlLinkCount, 0, `Found ${result.htmlLinkCount} internal links with .html: ${JSON.stringify(result.samples.slice(0, 5))}`);
  console.log(`✓ P0-4b Link Normalization Verified: All internal links across ${result.pagesCount} pages are canonical extensionless URLs.`);
});

test('P0-4b Fixture Test: Detect unnormalized .html internal links', () => {
  const tmpDir = path.join('/tmp', 'fixture_html_link_' + Date.now());
  fs.mkdirSync(tmpDir, { recursive: true });
  fs.writeFileSync(path.join(tmpDir, 'page.html'), '<a href="/zh/locks/us-deadbolt.html">Link</a>', 'utf8');
  
  const audit = checkNoHtmlInternalLinks(tmpDir);
  console.log(`[FIXTURE INTERCEPTION]: Caught ${audit.htmlLinkCount} unnormalized .html link`);
  assert.equal(audit.htmlLinkCount, 1);
  
  fs.rmSync(tmpDir, { recursive: true, force: true });
});
