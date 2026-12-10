import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';

function walk(dir) {
  let res = [];
  for (const f of fs.readdirSync(dir)) {
    const full = path.join(dir, f);
    if (fs.statSync(full).isDirectory()) res.push(...walk(full));
    else if (full.endsWith('.html')) res.push(full);
  }
  return res;
}

function normalize(raw) {
  if (!raw) return '';
  let u = raw.split('#')[0].split('?')[0].trim();
  if (u.startsWith('../')) u = '/' + u.replace(/^(\.\.\/)+/, '');
  if (u.startsWith('./')) u = '/' + u.replace(/^(\.\/)+/, '');
  if (!u.startsWith('/')) u = '/' + u;
  u = u.replace(/index\.html$/, '').replace(/\.html$/, '');
  u = u.replace(/\/+$/, '');
  return u === '' ? '/' : u;
}

const htmlFiles = walk('_site');
const allPages = new Set(htmlFiles.map(f => normalize('/' + f.replace(/^_site\/?/, ''))));
const localizedPages = new Set(Array.from(allPages).filter(p => p.startsWith('/zh') || p.startsWith('/en')));

const inLinks = new Map();
const outLinks = new Map();
for (const p of localizedPages) {
  inLinks.set(p, new Set());
  outLinks.set(p, new Set());
}

for (const f of htmlFiles) {
  const pageUrl = normalize('/' + f.replace(/^_site\/?/, ''));
  if (!localizedPages.has(pageUrl)) continue;

  const content = fs.readFileSync(f, 'utf8');
  const matches = content.matchAll(/href=["']([^"']+)["']/gi);
  for (const m of matches) {
    const target = normalize(m[1]);
    if (localizedPages.has(target) && target !== pageUrl) {
      outLinks.get(pageUrl).add(target);
      inLinks.get(target).add(pageUrl);
    }
  }
}

const dist = new Map();
for (const p of localizedPages) dist.set(p, -1);
const q = [];
for (const seed of ['/zh', '/en']) {
  if (localizedPages.has(seed)) { dist.set(seed, 0); q.push(seed); }
}

while (q.length > 0) {
  const curr = q.shift();
  const d = dist.get(curr);
  for (const next of (outLinks.get(curr) || [])) {
    if (dist.get(next) === -1) {
      dist.set(next, d + 1);
      q.push(next);
    }
  }
}

let unreach = 0;
let maxDepth = 0;

for (const p of localizedPages) {
  const d = dist.get(p);
  if (d === -1) unreach++;
  else if (d > maxDepth) maxDepth = d;
}

const unreachRatio = (unreach / localizedPages.size) * 100;
console.log(`[Reachability Audit] Localized pages: ${localizedPages.size}, Unreachable: ${unreach} (${unreachRatio.toFixed(1)}%), Max depth: ${maxDepth}`);

assert.ok(unreachRatio <= 5.0, `Unreachable ratio ${unreachRatio.toFixed(1)}% exceeds 5.0% threshold`);
console.log('✓ Accessibility reachability check passed (<= 5% unreachable)!');
