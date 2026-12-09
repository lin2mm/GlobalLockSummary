#!/usr/bin/env node
/**
 * tools/check_frozen_copy.mjs
 *
 * Verifies mandated frozen copy across the built static site.
 * STRICT RULE: This script ONLY reads actual built HTML files from _site/!
 * It NEVER evaluates content/ or src/ source files directly.
 */

import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const SITE_DIR = '_site';

if (!existsSync(SITE_DIR)) {
  console.error(`[check_frozen_copy] Error: ${SITE_DIR} directory does not exist! Please run node build.mjs first.`);
  process.exit(1);
}

// Load frozen copy definitions
const configPath = join('tools', 'frozen-copy.json');
if (!existsSync(configPath)) {
  console.error(`[check_frozen_copy] Error: ${configPath} does not exist!`);
  process.exit(1);
}

const config = JSON.parse(readFileSync(configPath, 'utf8'));
const { frozenItems = [], forbiddenTermsInZh = [] } = config;

// Helper to decode HTML entities and strip tags
function decodeAndNormalize(html) {
  let text = html
    .replace(/<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>/gi, ' ')
    .replace(/<style\b[^<]*(?:(?!<\/style>)<[^<]*)*<\/style>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&amp;/g, '&')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&rarr;/g, '→')
    .replace(/&darr;/g, '↓')
    .replace(/&middot;/g, '·')
    .replace(/&nbsp;/g, ' ');
  return text.replace(/\s+/g, ' ').trim();
}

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

// Find all HTML files in _site
const allHtmlFiles = getAllHtmlFiles(SITE_DIR);
const zhHtmlFiles = allHtmlFiles.filter(f => {
  const rel = f.replace(/\\/g, '/');
  return rel.includes('/zh/') || rel === `${SITE_DIR}/index.html`;
});

// Homepage & root mirror where forbidden legacy terms must strictly be 0:
const homepageScope = [
  `${SITE_DIR}/zh/index.html`,
  `${SITE_DIR}/index.html`
];

console.log(`[check_frozen_copy] Found ${allHtmlFiles.length} total HTML files in ${SITE_DIR} (${zhHtmlFiles.length} in Chinese scope).`);

let failureCount = 0;

// 1. Verify Forbidden legacy terms on homepage and root mirror
for (const term of forbiddenTermsInZh) {
  for (const f of homepageScope) {
    if (!existsSync(f)) continue;
    const raw = readFileSync(f, 'utf8');
    const norm = decodeAndNormalize(raw);
    if (norm.includes(term)) {
      console.error(`[FAIL] Forbidden term "${term}" found in homepage: ${f}`);
      failureCount++;
    }
  }
}

// 2. Verify Forbidden title "帮助完善 GlobalLockSummary" across all zh pages (replaced by "参与资料共建")
for (const f of zhHtmlFiles) {
  const raw = readFileSync(f, 'utf8');
  if (raw.includes('帮助完善 GlobalLockSummary')) {
    console.error(`[FAIL] Obsolete title "帮助完善 GlobalLockSummary" found in ${f}`);
    failureCount++;
  }
}

// 3. Verify Frozen items
for (const item of frozenItems) {
  const { text, allowedPages, scope, expectedOccurrencesPerPage, minOccurrencesPerPage, maxOccurrencesPerPage, checkInRaw = false } = item;

  if (scope === 'all_zh_pages') {
    for (const f of zhHtmlFiles) {
      const raw = readFileSync(f, 'utf8');
      const targetStr = checkInRaw ? raw : decodeAndNormalize(raw);
      const matches = targetStr.split(text).length - 1;
      
      let ok = true;
      if (minOccurrencesPerPage !== undefined && maxOccurrencesPerPage !== undefined) {
        ok = matches >= minOccurrencesPerPage && matches <= maxOccurrencesPerPage;
      } else {
        ok = matches === expectedOccurrencesPerPage;
      }

      if (!ok) {
        console.error(`[FAIL] Frozen copy mismatch in ${f}:`);
        console.error(`       Text: "${text}"`);
        console.error(`       Expected: ${minOccurrencesPerPage !== undefined ? `${minOccurrencesPerPage}~${maxOccurrencesPerPage}` : expectedOccurrencesPerPage}, Actual: ${matches}`);
        failureCount++;
      }
    }
  } else if (allowedPages && Array.isArray(allowedPages)) {
    // Check allowed pages
    for (const allowedRel of allowedPages) {
      const fullPath = join(SITE_DIR, allowedRel);
      if (!existsSync(fullPath)) {
        console.error(`[FAIL] Allowed page not found in build output: ${fullPath}`);
        failureCount++;
        continue;
      }
      const raw = readFileSync(fullPath, 'utf8');
      const targetStr = checkInRaw ? raw : decodeAndNormalize(raw);
      const matches = targetStr.split(text).length - 1;

      let ok = true;
      if (minOccurrencesPerPage !== undefined && maxOccurrencesPerPage !== undefined) {
        ok = matches >= minOccurrencesPerPage && matches <= maxOccurrencesPerPage;
      } else {
        ok = matches === expectedOccurrencesPerPage;
      }

      if (!ok) {
        console.error(`[FAIL] Frozen copy mismatch in allowed page ${fullPath}:`);
        console.error(`       Text: "${text}"`);
        console.error(`       Expected: ${minOccurrencesPerPage !== undefined ? `${minOccurrencesPerPage}~${maxOccurrencesPerPage}` : expectedOccurrencesPerPage}, Actual: ${matches}`);
        failureCount++;
      }
    }

    // Check that it does NOT appear in other pages
    const allowedSet = new Set(allowedPages.map(p => join(SITE_DIR, p).replace(/\\/g, '/')));
    for (const f of allHtmlFiles) {
      const normF = f.replace(/\\/g, '/');
      if (allowedSet.has(normF)) continue;
      const raw = readFileSync(f, 'utf8');
      const targetStr = checkInRaw ? raw : decodeAndNormalize(raw);
      if (targetStr.includes(text)) {
        console.error(`[FAIL] Frozen copy appeared in UNALLOWED page ${f}:`);
        console.error(`       Text: "${text}"`);
        failureCount++;
      }
    }
  }
}

if (failureCount > 0) {
  console.error(`[check_frozen_copy] Total failures: ${failureCount}. Verification FAILED.`);
  process.exit(1);
} else {
  console.log(`[check_frozen_copy] All frozen items and forbidden terms PASSED.`);
  process.exit(0);
}
