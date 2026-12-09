import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';

const OUT_DIR = '_site';

function getAllHtmlFiles(dir) {
  let results = [];
  const list = readdirSync(dir);
  for (const file of list) {
    const fullPath = join(dir, file);
    const stat = statSync(fullPath);
    if (stat && stat.isDirectory()) {
      results = results.concat(getAllHtmlFiles(fullPath));
    } else if (file.endsWith('.html')) {
      results.push(fullPath);
    }
  }
  return results;
}

const htmlFiles = getAllHtmlFiles(OUT_DIR);
let totalLinksChecked = 0;
let brokenLinks = [];

const HREF_REGEX = /<(?:a|link)[^>]+href=["']([^"']+)["']/gi;
const SRC_REGEX = /<(?:img|script|source)[^>]+(?:src|srcset)=["']([^"']+)["']/gi;

for (const file of htmlFiles) {
  const content = readFileSync(file, 'utf8');

  // Check hrefs
  let match;
  while ((match = HREF_REGEX.exec(content)) !== null) {
    const raw = match[1];
    checkTarget(file, raw, 'href');
  }

  // Check srcs
  while ((match = SRC_REGEX.exec(content)) !== null) {
    const raw = match[1];
    // handle srcset
    if (raw.includes(',')) {
      const parts = raw.split(',').map(s => s.trim().split(/\s+/)[0]);
      for (const p of parts) checkTarget(file, p, 'src');
    } else {
      const srcUrl = raw.split(/\s+/)[0];
      checkTarget(file, srcUrl, 'src');
    }
  }
}

function checkTarget(sourceFile, rawTarget, attr) {
  if (!rawTarget) return;
  if (rawTarget.startsWith('#')) return; // local anchor
  if (rawTarget.startsWith('http://') || rawTarget.startsWith('https://')) return; // external
  if (rawTarget.startsWith('mailto:') || rawTarget.startsWith('tel:') || rawTarget.startsWith('javascript:')) return;

  totalLinksChecked++;
  const urlPath = rawTarget.split('#')[0].split('?')[0];
  if (!urlPath) return; // anchor only

  let targetPath;
  if (urlPath.startsWith('/')) {
    targetPath = join(OUT_DIR, urlPath);
  } else {
    targetPath = join(dirname(sourceFile), urlPath);
  }

  if (targetPath.endsWith('/')) {
    targetPath = join(targetPath, 'index.html');
  }

  const exists = existsSync(targetPath) ||
                 existsSync(targetPath + '.html') ||
                 existsSync(join(targetPath, 'index.html'));

  if (!exists) {
    brokenLinks.push({
      source: sourceFile,
      raw: rawTarget,
      target: targetPath,
      attr
    });
  }
}

console.log(`[Site Link Checker] Scanned ${htmlFiles.length} HTML files in ${OUT_DIR}.`);
console.log(`[Site Link Checker] Verified ${totalLinksChecked} internal href/src references.`);
console.log(`[Site Link Checker] Broken references found: ${brokenLinks.length}`);

if (brokenLinks.length > 0) {
  console.log('\n--- Broken References List ---');
  for (const b of brokenLinks) {
    console.log(`- File: ${b.source}\n  ${b.attr}: ${b.raw}\n  Resolved: ${b.target}`);
  }
  process.exit(1);
} else {
  console.log('[Site Link Checker] Result: ALL INTERNAL LINKS AND ASSETS PASSED (0 broken).');
}
