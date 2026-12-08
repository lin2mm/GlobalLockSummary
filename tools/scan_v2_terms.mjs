import fs from 'node:fs';
import path from 'node:path';

const terms = [
  "彻底", "极致", "真正", "最高安全等级", "极易", "必须", "一定", "保证", "绝对", "100%", "实测", "Verified", "已核实", "已核对"
];

function scanDir(dir) {
  let res = [];
  for (const f of fs.readdirSync(dir)) {
    const full = path.join(dir, f);
    if (fs.statSync(full).isDirectory()) {
      if (f !== 'node_modules' && f !== '.git') res.push(...scanDir(full));
    } else if (/\.(md|json|html)$/.test(f)) {
      res.push(full);
    }
  }
  return res;
}

const contentFiles = scanDir('content');
const siteFiles = scanDir('_site');

function countTerms(files) {
  const counts = {};
  for (const t of terms) counts[t] = 0;
  for (const f of files) {
    const text = fs.readFileSync(f, 'utf8');
    for (const t of terms) {
      const m = text.match(new RegExp(t, 'gi'));
      if (m) counts[t] += m.length;
    }
  }
  return counts;
}

console.log('--- CONTENT COUNTS ---');
console.table(countTerms(contentFiles));

console.log('--- SITE COUNTS ---');
console.table(countTerms(siteFiles));
