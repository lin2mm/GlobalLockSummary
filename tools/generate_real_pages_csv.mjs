import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';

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
const urlToHtml = new Map();
const inLinks = new Map();
const outLinks = new Map();

for (const f of htmlFiles) {
  let url = '/' + f.replace(/^_site\/?/, '').replace(/index\.html$/, '').replace(/\.html$/, '');
  if (url === '/index') url = '/';
  if (url === '') url = '/';
  urlToHtml.set(url, f);
  inLinks.set(url, new Set());
  outLinks.set(url, new Set());
}

// 1. Parse links
for (const [url, f] of urlToHtml.entries()) {
  const content = fs.readFileSync(f, 'utf8');
  const hrefMatches = content.matchAll(/href=["'](\/[^"']*)["']/g);
  for (const m of hrefMatches) {
    let target = m[1].split('#')[0].split('?')[0];
    target = target.replace(/index\.html$/, '').replace(/\.html$/, '');
    if (target === '') target = '/';
    if (urlToHtml.has(target)) {
      outLinks.get(url).add(target);
      inLinks.get(target).add(url);
    }
  }
}

// 2. BFS distance from home /zh/ and /en/
const minDistance = new Map();
for (const u of urlToHtml.keys()) minDistance.set(u, 999);

const queue = [];
if (urlToHtml.has('/zh')) { minDistance.set('/zh', 0); queue.push('/zh'); }
if (urlToHtml.has('/en')) { minDistance.set('/en', 0); queue.push('/en'); }
if (urlToHtml.has('/')) { minDistance.set('/', 0); queue.push('/'); }

while (queue.length > 0) {
  const curr = queue.shift();
  const d = minDistance.get(curr);
  for (const next of (outLinks.get(curr) || [])) {
    if (minDistance.get(next) > d + 1) {
      minDistance.set(next, d + 1);
      queue.push(next);
    }
  }
}

// 3. Build CSV
let csv = 'url,title,h1,in_links,out_links,clicks_from_home,verified_sources,unverified_sources,word_count,last_modified\n';

for (const [url, f] of urlToHtml.entries()) {
  const content = fs.readFileSync(f, 'utf8');
  const h1Match = content.match(/<h1\b[^>]*>([\s\S]*?)<\/h1>/i);
  const h1 = h1Match ? h1Match[1].replace(/<[^>]+>/g, '').trim() : '';
  const titleMatch = content.match(/<title\b[^>]*>([\s\S]*?)<\/title>/i);
  const title = titleMatch ? titleMatch[1].replace(/<[^>]+>/g, '').trim() : h1;

  const inCount = inLinks.get(url)?.size || 0;
  const outCount = outLinks.get(url)?.size || 0;
  const dist = minDistance.get(url) === 999 ? -1 : minDistance.get(url);

  // Count source badges
  const verifiedCount = (content.match(/官方资料|A级|一级证据|官方权威/g) || []).length;
  const unverifiedCount = (content.match(/二手参考|工程假设|未获取|待核/g) || []).length;

  const textOnly = content.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ');
  const wordCount = textOnly.length;

  // Git modified date of source file if exists
  let mtime = '2026-09-16';
  try {
    const stat = fs.statSync(f);
    mtime = stat.mtime.toISOString().split('T')[0];
  } catch (e) {}

  csv += `"${url}","${title.replace(/"/g, '""')}","${h1.replace(/"/g, '""')}",${inCount},${outCount},${dist},${verifiedCount},${unverifiedCount},${wordCount},${mtime}\n`;
}

fs.writeFileSync('docs/LAUNCH_AUDIT/pages.csv', csv, 'utf8');
console.log(`✓ Real audit generated: docs/LAUNCH_AUDIT/pages.csv with ${urlToHtml.size} pages.`);
