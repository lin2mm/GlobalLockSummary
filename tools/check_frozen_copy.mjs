#!/usr/bin/env node
/**
 * check_frozen_copy.mjs
 * Validates mandated frozen copy, scope-based forbidden terms, and reports legacy inner page terms.
 * Reads ONLY the built artifacts in _site/.
 */

import fs from 'node:fs';
import path from 'node:path';

const SITE_DIR = path.resolve(process.env.CHECK_SITE_DIR || '_site');
const CONFIG_FILE = path.resolve('tools/frozen-copy.json');

if (!fs.existsSync(SITE_DIR)) {
  console.error(`[FAIL] Built site directory not found: ${SITE_DIR}. Please run build first.`);
  process.exit(1);
}

if (!fs.existsSync(CONFIG_FILE)) {
  console.error(`[FAIL] Frozen copy config not found: ${CONFIG_FILE}`);
  process.exit(1);
}

const config = JSON.parse(fs.readFileSync(CONFIG_FILE, 'utf8'));

// Helper to decode HTML entities and collapse whitespaces
function decodeAndNormalize(html) {
  let s = html
    .replace(/&nbsp;/g, ' ')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&amp;/g, '&')
    .replace(/&quot;/g, '"')
    .replace(/&#39;/g, "'")
    .replace(/&mdash;/g, '—')
    .replace(/&ndash;/g, '–');
  return s.replace(/\s+/g, ' ');
}

function stripTags(html) {
  return html.replace(/<[^>]+>/g, ' ');
}

// Recursively collect all HTML files in _site
function getAllHtmlFiles(dir) {
  let results = [];
  const entries = fs.readdirSync(dir, { withFileTypes: true });
  for (const entry of entries) {
    const fullPath = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      results = results.concat(getAllHtmlFiles(fullPath));
    } else if (entry.isFile() && entry.name.endsWith('.html')) {
      results.push(fullPath);
    }
  }
  return results;
}

const allHtmlFiles = getAllHtmlFiles(SITE_DIR);
const zhHtmlFiles = allHtmlFiles.filter(f => {
  const rel = path.relative(SITE_DIR, f).replace(/\\/g, '/');
  return rel.startsWith('zh/') || rel === 'index.html';
});

let failureCount = 0;
const errors = [];

// Track findings for sectioned reporting
let homeHits = 0;
let navHits = 0;
let footerHits = 0;
let globalHits = 0;

console.log('======================================================');
console.log('   GlobalLockSummary Frozen Copy & Scope Validator   ');
console.log('======================================================');
console.log(`Scanning ${allHtmlFiles.length} HTML files (${zhHtmlFiles.length} Chinese target pages)...`);

// 1. Check frozen items
for (const item of config.frozenItems) {
  const checkPages = [];
  if (item.allowedPages) {
    for (const rel of item.allowedPages) {
      const full = path.join(SITE_DIR, rel);
      if (fs.existsSync(full)) {
        checkPages.push(full);
      } else {
        errors.push(`[FROZEN ITEM MISSING PAGE] Target page ${rel} does not exist in _site!`);
        failureCount++;
      }
    }
  } else if (item.scope === 'all_zh_pages') {
    checkPages.push(...zhHtmlFiles);
  }

  for (const pagePath of checkPages) {
    const relPage = path.relative(SITE_DIR, pagePath).replace(/\\/g, '/');
    const rawContent = fs.readFileSync(pagePath, 'utf8');
    const processedContent = item.checkInRaw ? rawContent : stripTags(rawContent);
    const normalized = decodeAndNormalize(processedContent);
    const targetText = decodeAndNormalize(item.text);

    let count = 0;
    let pos = 0;
    while ((pos = normalized.indexOf(targetText, pos)) !== -1) {
      count++;
      pos += targetText.length;
    }

    let isOk = false;
    if (typeof item.expectedOccurrencesPerPage === 'number') {
      isOk = count === item.expectedOccurrencesPerPage;
    } else {
      const min = typeof item.minOccurrencesPerPage === 'number' ? item.minOccurrencesPerPage : 1;
      const max = typeof item.maxOccurrencesPerPage === 'number' ? item.maxOccurrencesPerPage : 999;
      isOk = count >= min && count <= max;
    }

    if (!isOk) {
      errors.push(`[FROZEN MISMATCH] Item: "${item.text}" (id: ${item.id || 'none'})\n  Page: ${relPage}\n  Expected: ${item.expectedOccurrencesPerPage ?? `${item.minOccurrencesPerPage}-${item.maxOccurrencesPerPage}`}, Actual: ${count}`);
      failureCount++;
    }
  }
}

// 2. Check forbidden scopes
const headerRe = /<header class="site-header">[\s\S]*?<\/header>/i;
const footerRe = /<footer\b[^>]*>[\s\S]*?<\/footer>/i;
const fiveStepRe = /<section\b[^>]*id="core-capabilities"[^>]*>[\s\S]*?<\/section>/i;

const legacyInnerHits = [];

for (const scopeCfg of config.forbiddenScopes) {
  const scopeName = scopeCfg.scope;

  if (scopeName === 'home') {
    for (const rel of scopeCfg.pages) {
      const pagePath = path.join(SITE_DIR, rel);
      if (!fs.existsSync(pagePath)) continue;
      const raw = fs.readFileSync(pagePath, 'utf8');
      const norm = decodeAndNormalize(stripTags(raw));
      for (const term of scopeCfg.terms) {
        const normTerm = decodeAndNormalize(term);
        let c = 0, p = 0;
        while ((p = norm.indexOf(normTerm, p)) !== -1) {
          c++;
          p += normTerm.length;
        }
        if (c > 0) {
          homeHits += c;
          globalHits += c;
          errors.push(`[FORBIDDEN IN HOME] Term "${term}" appeared ${c} time(s) in ${rel}`);
          failureCount++;
        }
      }
    }
  } else if (scopeName === 'five-step') {
    for (const rel of scopeCfg.pages) {
      const pagePath = path.join(SITE_DIR, rel);
      if (!fs.existsSync(pagePath)) continue;
      const raw = fs.readFileSync(pagePath, 'utf8');
      const m = raw.match(fiveStepRe);
      if (m) {
        const normSection = decodeAndNormalize(stripTags(m[0]));
        for (const term of scopeCfg.terms) {
          const normTerm = decodeAndNormalize(term);
          let c = 0, p = 0;
          while ((p = normSection.indexOf(normTerm, p)) !== -1) {
            c++;
            p += normTerm.length;
          }
          if (c > 0) {
            errors.push(`[FORBIDDEN IN FIVE-STEP] Term "${term}" appeared ${c} time(s) in ${rel} #${scopeCfg.sectionSelector}`);
            failureCount++;
          }
        }
      }
    }
  } else if (scopeName === 'nav') {
    for (const f of allHtmlFiles) {
      const rel = path.relative(SITE_DIR, f).replace(/\\/g, '/');
      const raw = fs.readFileSync(f, 'utf8');
      const m = raw.match(headerRe);
      if (m) {
        const normNav = decodeAndNormalize(stripTags(m[0]));
        for (const term of scopeCfg.terms) {
          const normTerm = decodeAndNormalize(term);
          let c = 0, p = 0;
          while ((p = normNav.indexOf(normTerm, p)) !== -1) {
            c++;
            p += normTerm.length;
          }
          if (c > 0) {
            navHits += c;
            globalHits += c;
            errors.push(`[FORBIDDEN IN NAV] Term "${term}" appeared ${c} time(s) in nav of ${rel}`);
            failureCount++;
          }
        }
      }
    }
  } else if (scopeName === 'footer') {
    for (const f of allHtmlFiles) {
      const rel = path.relative(SITE_DIR, f).replace(/\\/g, '/');
      const raw = fs.readFileSync(f, 'utf8');
      const m = raw.match(footerRe);
      if (m) {
        const normFooter = decodeAndNormalize(stripTags(m[0]));
        for (const term of scopeCfg.terms) {
          const normTerm = decodeAndNormalize(term);
          let c = 0, p = 0;
          while ((p = normFooter.indexOf(normTerm, p)) !== -1) {
            c++;
            p += normTerm.length;
          }
          if (c > 0) {
            footerHits += c;
            globalHits += c;
            errors.push(`[FORBIDDEN IN FOOTER] Term "${term}" appeared ${c} time(s) in footer of ${rel}`);
            failureCount++;
          }
        }
      }
    }
  } else if (scopeName === 'all-zh') {
    // Zero-tolerance forbidden check across all visible text of _site/zh/ and _site/index.html
    for (const f of zhHtmlFiles) {
      const rel = path.relative(SITE_DIR, f).replace(/\\/g, '/');
      const raw = fs.readFileSync(f, 'utf8');
      const normAll = decodeAndNormalize(stripTags(raw));
      for (const term of scopeCfg.terms) {
        const normTerm = decodeAndNormalize(term);
        let p = 0;
        while ((p = normAll.indexOf(normTerm, p)) !== -1) {
          let isFalsePositive = false;
          if (term === '认锁' && p > 0) {
            const charBefore = normAll[p - 1];
            if (['确', '辨', '默', '否'].includes(charBefore)) {
              isFalsePositive = true;
            }
          }
          if (!isFalsePositive) {
            errors.push(`[FORBIDDEN IN ALL-ZH] Term "${term}" appeared in visible text of ${rel}`);
            failureCount++;
            globalHits++;
          }
          p += normTerm.length;
        }
      }
    }
  } else if (scopeName === 'inner-legacy') {
    // Scan inner pages (excluding home zh/index.html & index.html) body only
    // Use word boundary filtering to exclude false-positive substrings like "确认锁"
    for (const f of zhHtmlFiles) {
      const rel = path.relative(SITE_DIR, f).replace(/\\/g, '/');
      if (rel === 'index.html' || rel === 'zh/index.html') continue;
      const raw = fs.readFileSync(f, 'utf8');
      const bodyOnly = raw.replace(headerRe, '').replace(footerRe, '');
      const normBody = decodeAndNormalize(stripTags(bodyOnly));
      for (const term of scopeCfg.terms) {
        const normTerm = decodeAndNormalize(term);
        let p = 0;
        while ((p = normBody.indexOf(normTerm, p)) !== -1) {
          // Boundary check for "认锁": exclude if preceded by "确", "辨", "默", "否"
          let isFalsePositive = false;
          if (term === '认锁' && p > 0) {
            const charBefore = normBody[p - 1];
            if (['确', '辨', '默', '否'].includes(charBefore)) {
              isFalsePositive = true;
            }
          }
          if (!isFalsePositive) {
            const before10 = normBody.slice(Math.max(0, p - 10), p);
            const after10 = normBody.slice(p + normTerm.length, Math.min(normBody.length, p + normTerm.length + 10));
            legacyInnerHits.push({ page: rel, term, before: before10, after: after10 });
          }
          p += normTerm.length;
        }
      }
    }
  }
}

console.log('\n--- 检查统计概览 ---');
console.log(`全站违规命中: ${globalHits}`);
console.log(`首页违规命中: ${homeHits}`);
console.log(`导航违规命中: ${navHits}`);
console.log(`页脚违规命中: ${footerHits}`);

console.log(`\n--- 遗留内页清单 (scope=inner-legacy, 词边界匹配, 共 ${legacyInnerHits.length} 处命中) ---`);
if (legacyInnerHits.length === 0) {
  console.log('  (无遗留内页命中)');
} else {
  legacyInnerHits.sort((a, b) => a.page.localeCompare(b.page) || a.term.localeCompare(b.term));
  for (const h of legacyInnerHits) {
    console.log(`  [LEGACY] ${h.page} 命中「${h.term}」: ...${h.before}[${h.term}]${h.after}...`);
  }
}

if (failureCount > 0) {
  console.error(`\n❌ [FAIL] Check failed with ${failureCount} error(s):`);
  for (const err of errors) {
    console.error('  ' + err);
  }
  process.exit(1);
} else {
  console.log('\n✅ [PASS] All frozen copy & forbidden scopes checks passed successfully!');
  process.exit(0);
}
