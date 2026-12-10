import fs from 'node:fs';
import path from 'node:path';

// Standalone offline-safe image downloader script for local execution
const csvPath = path.resolve('content/catalog/image_sources.csv');
const failedCsv = path.resolve('docs/IMAGE_FAILED.csv');

if (!fs.existsSync(csvPath)) {
  console.error('Missing content/catalog/image_sources.csv');
  process.exit(1);
}

const lines = fs.readFileSync(csvPath, 'utf8').trim().split('\n').slice(1);
const failed = [['Device', 'Page_URL', 'Reason']];

console.log(`Starting fetch_images tool for ${lines.length} devices...`);

for (const line of lines) {
  const [device, pageUrl, sourceType, rightsHolder] = line.split(',');
  try {
    console.log(`Querying ${device} at ${pageUrl}...`);
    const res = await fetch(pageUrl, {
      headers: { 'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)' },
      signal: AbortSignal.timeout(6000)
    });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const html = await res.text();
    const ogMatch = html.match(/<meta\s+property=["']og:image["']\s+content=["']([^"']+)["']/i);
    if (!ogMatch) throw new Error('og:image meta tag not found');
    console.log(`Found image: ${ogMatch[1]}`);
  } catch (e) {
    console.log(`Failed for ${device}: ${e.message}`);
    failed.push([device, pageUrl, e.message]);
  }
}

fs.writeFileSync(failedCsv, failed.map(r => r.join(',')).join('\n'), 'utf8');
console.log(`Done. Recorded ${failed.length - 1} failed fetches to docs/IMAGE_FAILED.csv`);
