import fs from 'node:fs';
import path from 'node:path';

function walk(dir) {
  let res = [];
  for (const f of fs.readdirSync(dir)) {
    const full = path.join(dir, f);
    if (fs.statSync(full).isDirectory()) res.push(...walk(full));
    else if (full.endsWith('.html')) res.push(full);
  }
  return res;
}

const htmlFiles = walk('_site');
const urlToH1 = new Map();

for (const f of htmlFiles) {
  let url = '/' + f.replace(/^_site\/?/, '').replace(/index\.html$/, '').replace(/\.html$/, '');
  if (url === '/index') url = '/';
  if (url === '') url = '/';
  const content = fs.readFileSync(f, 'utf8');
  const h1Match = content.match(/<h1\b[^>]*>([\s\S]*?)<\/h1>/i);
  const h1 = h1Match ? h1Match[1].replace(/<[^>]+>/g, '').trim() : '';
  urlToH1.set(url, h1);
}

function calcSimilarity(a, b) {
  if (!a || !b) return 0;
  a = a.toLowerCase().replace(/[^a-z0-9\u4e00-\u9fa5]/g, '');
  b = b.toLowerCase().replace(/[^a-z0-9\u4e00-\u9fa5]/g, '');
  if (a === b) return 1.0;
  if (b.includes(a) || a.includes(b)) return 0.85;
  // Jaccard similarity of 2-grams
  const getBigrams = str => {
    const s = new Set();
    for (let i = 0; i < str.length - 1; i++) s.add(str.slice(i, i + 2));
    return s;
  };
  const setA = getBigrams(a);
  const setB = getBigrams(b);
  if (setA.size === 0 || setB.size === 0) return 0.1;
  let intersection = 0;
  for (const item of setA) {
    if (setB.has(item)) intersection++;
  }
  return intersection / (setA.size + setB.size - intersection);
}

const links = [];
for (const f of htmlFiles) {
  const content = fs.readFileSync(f, 'utf8');
  const matches = content.matchAll(/<a\b[^>]*href=["'](\/[^"']*)["'][^>]*>([\s\S]*?)<\/a>/gi);
  for (const m of matches) {
    let target = m[1].split('#')[0].split('?')[0].replace(/index\.html$/, '').replace(/\.html$/, '');
    if (target === '') target = '/';
    const text = m[2].replace(/<[^>]+>/g, '').trim();
    if (text && urlToH1.has(target)) {
      const h1 = urlToH1.get(target);
      const score = calcSimilarity(text, h1);
      links.push({ text, target, h1, score });
    }
  }
}

// Deduplicate
const uniqueLinks = new Map();
for (const l of links) {
  const key = `${l.text} -> ${l.target}`;
  if (!uniqueLinks.has(key)) uniqueLinks.set(key, l);
}

const allRows = Array.from(uniqueLinks.values());
allRows.sort((a, b) => a.score - b.score);

let csv = 'link_text,target_url,target_h1,similarity_score\n';
let lowCount = 0;
for (const r of allRows) {
  if (r.score < 0.3) lowCount++;
  csv += `"${r.text.replace(/"/g, '""')}","${r.target}","${r.h1.replace(/"/g, '""')}",${r.score.toFixed(2)}\n`;
}

fs.writeFileSync('docs/LAUNCH_AUDIT/link_semantic.csv', csv, 'utf8');
console.log(`✓ link_semantic.csv generated: Total links = ${allRows.length}, Low similarity (<0.3) = ${lowCount}`);
