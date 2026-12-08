import fs from 'node:fs';
import path from 'node:path';

const outDir = 'docs/LAUNCH_AUDIT/site_text';
fs.mkdirSync(outDir, { recursive: true });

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
const pagesJson = JSON.parse(fs.readFileSync('content/catalog/pages.json', 'utf8'));
const stageMap = new Map(pagesJson.map(p => [p.url, p.stage]));

const zhFilesByStage = {};
const enFilesByStage = {};

for (const f of htmlFiles) {
  let url = '/' + f.replace(/^_site\/?/, '').replace(/index\.html$/, '').replace(/\.html$/, '');
  if (url === '/index') url = '/';
  if (url === '') url = '/';
  
  const isZh = url.startsWith('/zh') || url === '/';
  const stage = stageMap.get(url) ?? 1;

  const content = fs.readFileSync(f, 'utf8');
  const titleMatch = content.match(/<title\b[^>]*>([\s\S]*?)<\/title>/i);
  const title = titleMatch ? titleMatch[1].replace(/<[^>]+>/g, '').trim() : '';
  const bodyText = content.replace(/<script\b[^>]*>[\s\S]*?<\/script>/gi, '')
                          .replace(/<style\b[^>]*>[\s\S]*?<\/style>/gi, '')
                          .replace(/<[^>]+>/g, ' ')
                          .replace(/\s+/g, ' ')
                          .trim();

  const entry = `${url} | ${title} | 阶段 ${stage}\n${bodyText}\n\n====================\n\n`;

  const bucket = isZh ? zhFilesByStage : enFilesByStage;
  if (!bucket[stage]) bucket[stage] = [];
  bucket[stage].push({ url, text: entry, len: entry.length });
}

const manifest = [];

function writeChunks(bucket, lang) {
  for (const [st, list] of Object.entries(bucket)) {
    let currentChunk = '';
    let part = 1;
    let pageCount = 0;

    for (const item of list) {
      if (currentChunk.length + item.len > 100000 && currentChunk.length > 0) {
        const fname = `${lang}_stage_${st}_part_${part}.txt`;
        const fpath = path.join(outDir, fname);
        fs.writeFileSync(fpath, currentChunk, 'utf8');
        manifest.push({ file: fname, pages: pageCount, chars: currentChunk.length });
        currentChunk = '';
        part++;
        pageCount = 0;
      }
      currentChunk += item.text;
      pageCount++;
    }

    if (currentChunk.length > 0) {
      const fname = `${lang}_stage_${st}_part_${part}.txt`;
      const fpath = path.join(outDir, fname);
      fs.writeFileSync(fpath, currentChunk, 'utf8');
      manifest.push({ file: fname, pages: pageCount, chars: currentChunk.length });
    }
  }
}

writeChunks(zhFilesByStage, 'zh');
writeChunks(enFilesByStage, 'en');

console.log('Exported site text manifest:');
console.table(manifest);
