import fs from 'node:fs';
import path from 'node:path';

const siteDir = '_site';
function walk(dir) {
  let res = [];
  for (const f of fs.readdirSync(dir)) {
    const full = path.join(dir, f);
    if (fs.statSync(full).isDirectory()) res.push(...walk(full));
    else if (full.endsWith('.html')) res.push(full);
  }
  return res;
}

const htmlFiles = walk(siteDir);

function normalizeUrl(raw) {
  if (!raw) return '';
  let u = raw.split('#')[0].split('?')[0].trim();
  // remove relative dots
  if (u.startsWith('../')) u = '/' + u.replace(/^(\.\.\/)+/, '');
  if (u.startsWith('./')) u = '/' + u.replace(/^(\.\/)+/, '');
  if (!u.startsWith('/')) u = '/' + u;
  u = u.replace(/index\.html$/, '').replace(/\.html$/, '');
  u = u.replace(/\/+$/, '');
  if (u === '') u = '/';
  return u;
}

const allPages = new Set();
for (const f of htmlFiles) {
  let u = '/' + f.replace(/^_site\/?/, '');
  allPages.add(normalizeUrl(u));
}

const inLinks = new Map();
const outLinks = new Map();
for (const p of allPages) {
  inLinks.set(p, new Set());
  outLinks.set(p, new Set());
}

for (const f of htmlFiles) {
  let pageUrl = normalizeUrl('/' + f.replace(/^_site\/?/, ''));
  const content = fs.readFileSync(f, 'utf8');
  const matches = content.matchAll(/href=["']([^"']+)["']/gi);
  for (const m of matches) {
    const target = normalizeUrl(m[1]);
    if (allPages.has(target) && target !== pageUrl) {
      outLinks.get(pageUrl).add(target);
      inLinks.get(target).add(pageUrl);
    }
  }
}

// BFS from /zh and /en
const dist = new Map();
for (const p of allPages) dist.set(p, -1);

const q = [];
for (const seed of ['/zh', '/en', '/']) {
  if (allPages.has(seed)) {
    dist.set(seed, 0);
    q.push(seed);
  }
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

let zeroIn = 0;
let zeroOut = 0;
let unreachable = 0;
const unreachableList = [];

for (const p of allPages) {
  const inc = inLinks.get(p).size;
  const outc = outLinks.get(p).size;
  const d = dist.get(p);
  if (inc === 0) zeroIn++;
  if (outc === 0) zeroOut++;
  if (d === -1) {
    unreachable++;
    unreachableList.push({ url: p, in_links: inc, out_links: outc });
  }
}

console.log(`Normalized BFS: Total pages=${allPages.size}`);
console.log(`Unreachable (clicks = -1): ${unreachable} (${(unreachable/allPages.size*100).toFixed(1)}%)`);
console.log(`In-links = 0: ${zeroIn}`);
console.log(`Out-links = 0: ${zeroOut}`);
console.log('Sample 10 unreachable pages:', unreachableList.slice(0, 10));
