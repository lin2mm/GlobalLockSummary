import fs from 'node:fs';
import path from 'node:path';

function walk(dir) {
  let files = [];
  if (!fs.existsSync(dir)) return files;
  for (const f of fs.readdirSync(dir)) {
    const full = path.join(dir, f);
    if (fs.statSync(full).isDirectory()) files.push(...walk(full));
    else files.push(full);
  }
  return files;
}

const htmlFiles = walk('_site').filter(f => f.endsWith('.html'));
const pages = [];

for (const f of htmlFiles) {
  const rel = f.replace(/^_site\/?/, '');
  const isZh = rel.startsWith('zh/');
  const isEn = rel.startsWith('en/');
  const lang = isZh ? 'zh' : (isEn ? 'en' : 'zh');
  
  // URL path
  let url = '/' + rel.replace(/index\.html$/, '').replace(/\.html$/, '');
  if (url === '/index') url = '/';

  const content = fs.readFileSync(f, 'utf8');
  const h1Match = content.match(/<h1\b[^>]*>([\s\S]*?)<\/h1>/i);
  const title = h1Match ? h1Match[1].replace(/<[^>]+>/g, '').trim() : path.basename(rel, '.html');

  // Determine stage 0-6
  let stage = 0;
  if (rel.includes('design-guide') || rel.includes('locks/')) stage = 1;
  else if (rel.includes('dimension-reference') || rel.includes('locks/table')) stage = 2;
  else if (rel.includes('torque-current') || rel.includes('power-battery')) stage = 3;
  else if (rel.includes('state-sensing') || rel.includes('frame-module') || rel.includes('sensor-')) stage = 4;
  else if (rel.includes('drive-protection')) stage = 5;
  else if (rel.includes('open-items')) stage = 6;
  else if (rel.includes('competitors')) stage = 0;

  // Determine category
  let category = '方法与来源';
  if (rel.includes('locks/') || rel.includes('standards/')) category = '锁型与标准';
  else if (rel.includes('competitors') || rel.includes('brands')) category = '竞品与品牌';
  else if (rel.includes('adapters') || rel.includes('devices/')) category = '部件与工具';
  else if (rel.includes('field-issues') || rel.includes('install-gallery') || rel.includes('categories/')) category = '现场与案例';

  // Determine depth L1, L2, L3
  let depth = 'L2';
  if (rel === 'zh/index.html' || rel === 'en/index.html' || rel === 'index.html' || rel === 'zh/site-map.html' || rel === 'en/site-map.html') {
    depth = 'L1';
  } else if (rel.includes('/sources/') || rel.includes('locks/au-') || rel.includes('locks/eu-') || rel.includes('locks/us-')) {
    depth = 'L3';
  }

  pages.push({
    url,
    title: { [lang]: title },
    stage,
    relatedStages: [stage],
    category,
    depth,
    confidenceWorstTier: (rel.includes('tedee-2022') || rel.includes('danalock')) ? '二手参考' : '官方资料',
    pageType: rel.includes('/index.html') ? 'index' : 'detail',
    relPath: rel
  });
}

fs.writeFileSync('content/catalog/pages.json', JSON.stringify(pages, null, 2), 'utf8');
console.log(`✓ Generated content/catalog/pages.json with ${pages.length} pages.`);
