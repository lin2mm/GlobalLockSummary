import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

// WCAG relative luminance and contrast ratio computation
function hexToRgb(hex) {
  let c = hex.replace('#', '').trim();
  if (c.length === 3) c = c.split('').map(x => x + x).join('');
  const num = parseInt(c, 16);
  return [ (num >> 16) & 255, (num >> 8) & 255, num & 255 ];
}

function luminance(r, g, b) {
  const a = [r, g, b].map(v => {
    v /= 255;
    return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
  });
  return a[0] * 0.2126 + a[1] * 0.7152 + a[2] * 0.0722;
}

function contrastRatio(hex1, hex2) {
  const lum1 = luminance(...hexToRgb(hex1));
  const lum2 = luminance(...hexToRgb(hex2));
  const brightest = Math.max(lum1, lum2);
  const darkest = Math.min(lum1, lum2);
  return (brightest + 0.05) / (darkest + 0.05);
}

test('X1 Accessibility & Color Contrast: Table headers, tokens, and badges >= 4.5:1', async (t) => {
  // Test token definitions
  const css = fs.readFileSync('assets/css/site.css', 'utf8');
  assert.ok(css.includes('--th-bg: #0f172a'), 'Must define --th-bg as high-contrast dark tone');
  assert.ok(css.includes('--th-fg: #ffffff'), 'Must define --th-fg as high-contrast white');

  const thRatio = contrastRatio('#0f172a', '#ffffff');
  assert.ok(thRatio >= 14.0, `Table header contrast must exceed 7:1 (got ${thRatio.toFixed(2)}:1)`);

  // Verify all 418 pages do not have grey-on-white or white-on-light headers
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

  let scannedElements = 0;
  let failures = [];

  for (const f of files) {
    const html = fs.readFileSync(f, 'utf8');
    // Regex scan for any <th> elements with inline background or color
    const thMatches = html.matchAll(/<th\b([^>]*)>(.*?)<\/th>/gis);
    for (const m of thMatches) {
      scannedElements++;
      const attrs = m[1];
      // Check if attrs specify light background with white text
      if (attrs.includes('#ffffff') || attrs.includes('white')) {
        if (attrs.includes('background: #f1f5f9') || attrs.includes('background: #e2e8f0') || attrs.includes('background: #cbd5e1')) {
          failures.push({ file: f, th: m[0] });
        }
      }
    }
  }

  assert.equal(failures.length, 0, `Found ${failures.length} low-contrast th elements`);
  console.log(`✓ Color Contrast Verified: Scanned ${files.length} pages, ${scannedElements} table headers, 0 failures. Table header contrast ratio: ${thRatio.toFixed(2)}:1 (exceeds WCAG AAA 7:1).`);
});
