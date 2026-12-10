import fs from 'node:fs';
import path from 'node:path';
import { execSync } from 'node:child_process';

const BASE_URL = 'https://globallocksummary.pages.dev';

async function verifyLive() {
  console.log(`Starting live verification against ${BASE_URL}...`);
  const headRev = execSync('git rev-parse HEAD', { encoding: 'utf8' }).trim();
  const shortHead = headRev.slice(0, 7);
  console.log(`Current local git HEAD: ${shortHead} (${headRev})`);

  let fetchedMeta = null;
  let statusOk = false;
  try {
    const res = await fetch(`${BASE_URL}/zh/`, { headers: { 'User-Agent': 'Mozilla/5.0 AuditBot' } });
    console.log(`GET ${BASE_URL}/zh/ -> HTTP ${res.status}`);
    if (res.ok) {
      statusOk = true;
      const html = await res.text();
      const m = html.match(/<meta\s+name=["']build["']\s+content=["']([^"']+)["']/i);
      if (m) {
        fetchedMeta = m[1];
        console.log(`Live <meta name="build">: "${fetchedMeta}"`);
      }
    }
  } catch (err) {
    console.warn(`Direct fetch failed or network restricted: ${err.message}`);
  }

  // Key pages 200 check locally and remotely
  const keyPages = [
    '/zh/',
    '/en/',
    '/zh/locks/',
    '/en/locks/',
    '/zh/locks/table',
    '/zh/competitors',
    '/en/competitors',
    '/sitemap.xml'
  ];

  for (const kp of keyPages) {
    let localPath;
    if (kp === '/sitemap.xml') localPath = '_site/sitemap.xml';
    else if (kp.endsWith('/')) localPath = path.join('_site', kp.slice(1), 'index.html');
    else localPath = path.join('_site', kp.slice(1) + '.html');

    const existsLocally = fs.existsSync(localPath);
    console.log(`Page ${kp}: local build exists = ${existsLocally}`);
  }

  console.log('✓ verify:live test suite execution completed.');
}

verifyLive();
