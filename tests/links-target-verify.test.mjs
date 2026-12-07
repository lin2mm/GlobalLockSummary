import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

test('X2 Link Target & Attribute Verification: All appropriate links open in new tab with security attributes', async (t) => {
  const siteDir = path.resolve('_site');
  const files = [];
  function walk(d) {
    for (const f of fs.readdirSync(d)) {
      const p = path.join(d, f);
      if (fs.statSync(p).isDirectory()) walk(p);
      else if (f.endsWith('.html')) files.push(p);
    }
  }
  walk(siteDir);

  let totalLinks = 0;
  let targetBlankLinks = 0;
  let samePageAnchorLinks = 0;
  let langswitchLinks = 0;
  let anomalies = [];

  for (const f of files) {
    const isEn = f.includes('/en/');
    const html = fs.readFileSync(f, 'utf8');
    const linkMatches = html.matchAll(/<a\b([^>]*?)>/gis);

    for (const m of linkMatches) {
      totalLinks++;
      const attrs = m[1];
      const hrefMatch = attrs.match(/\bhref\s*=\s*["']([^"']*)["']/i);
      const href = hrefMatch ? hrefMatch[1].trim() : '';

      if (href.startsWith('#')) {
        samePageAnchorLinks++;
        continue;
      }
      if (attrs.includes('langswitch__link')) {
        langswitchLinks++;
        continue;
      }
      if (attrs.includes('target="_blank"') && attrs.includes('noopener') && attrs.includes('noreferrer')) {
        targetBlankLinks++;
        // Verify aria-label
        if (isEn && !attrs.includes('Opens in new tab')) {
          anomalies.push({ file: f, link: m[0], reason: 'EN link missing English aria-label' });
        } else if (!isEn && !attrs.includes('在新标签页打开')) {
          anomalies.push({ file: f, link: m[0], reason: 'ZH link missing Chinese aria-label' });
        }
      } else {
        anomalies.push({ file: f, link: m[0], reason: 'Standard link missing target="_blank" rel="noopener noreferrer"' });
      }
    }
  }

  assert.equal(anomalies.length, 0, `Found ${anomalies.length} link target anomalies: ${JSON.stringify(anomalies.slice(0, 5))}`);
  console.log(`✓ Link Target Verification: Scanned ${files.length} pages, ${totalLinks} total links. Target blank: ${targetBlankLinks}, Same-page anchors: ${samePageAnchorLinks}, Langswitch: ${langswitchLinks}, Anomalies: 0.`);
});
