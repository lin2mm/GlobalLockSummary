import fs from 'node:fs';
import path from 'node:path';

const outPath = path.resolve('docs/LINK_CHECK.csv');
fs.mkdirSync(path.dirname(outPath), { recursive: true });

const links = [];

// 1. Read reviews_audit.json
try {
  const reviews = JSON.parse(fs.readFileSync('content/catalog/reviews_audit.json', 'utf8'));
  for (const r of reviews) {
    if (r.url) links.push({ type: 'review', id: r.id, url: r.url });
  }
} catch (e) {}

// 2. Read image_credits.json
try {
  const credits = JSON.parse(fs.readFileSync('content/catalog/image_credits.json', 'utf8'));
  for (const c of credits) {
    if (c.source_url) links.push({ type: 'image_credit', id: c.image_id, url: c.source_url });
  }
} catch (e) {}

console.log(`Checking ${links.length} external links...`);

const rows = [['Type', 'ID', 'URL', 'HTTP_Status', 'Page_Title_Or_Error']];

for (const item of links) {
  try {
    const res = await fetch(item.url, {
      method: 'GET',
      headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)' },
      signal: AbortSignal.timeout(5000)
    });
    const text = await res.text();
    const titleMatch = text.match(/<title[^>]*>([^<]*)<\/title>/i);
    const title = titleMatch ? titleMatch[1].trim().replace(/,/g, ' ') : '';
    rows.push([item.type, item.id, item.url, res.status, title || 'OK']);
    console.log(`[${res.status}] ${item.url}`);
  } catch (err) {
    rows.push([item.type, item.id, item.url, 'ERROR', err.message.replace(/,/g, ' ')]);
    console.log(`[ERROR] ${item.url} -> ${err.message}`);
  }
}

const csvContent = rows.map(r => r.join(',')).join('\n');
fs.writeFileSync(outPath, csvContent, 'utf8');
console.log(`Wrote ${rows.length - 1} results to ${outPath}`);
