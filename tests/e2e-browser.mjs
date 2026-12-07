import { createServer } from 'node:http';
import { readFileSync, existsSync, statSync, mkdirSync, writeFileSync } from 'node:fs';
import { join, extname } from 'node:path';
import { chromium } from 'playwright';

const PORT = 8089;
const OUT = join(process.cwd(), '_site');

const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'application/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.svg': 'image/svg+xml',
  '.txt': 'text/plain; charset=utf-8',
};

// 1. Start local static server
const server = createServer((req, res) => {
  let urlPath = req.url.split('?')[0].split('#')[0];
  if (urlPath.endsWith('/')) urlPath += 'index.html';
  let filePath = join(OUT, urlPath);
  if (!existsSync(filePath) && existsSync(filePath + '.html')) {
    filePath += '.html';
  } else if (!existsSync(filePath) && existsSync(join(filePath, 'index.html'))) {
    filePath = join(filePath, 'index.html');
  }

  if (existsSync(filePath) && statSync(filePath).isFile()) {
    const ext = extname(filePath);
    res.writeHead(200, { 'Content-Type': MIME[ext] || 'application/octet-stream' });
    res.end(readFileSync(filePath));
  } else {
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('404 Not Found');
  }
});

server.listen(PORT, async () => {
  console.log(`E2E Static test server running at http://localhost:${PORT}`);
  mkdirSync('e2e-report', { recursive: true });

  let browser;
  const results = [];
  try {
    browser = await chromium.launch({ headless: true });
    
    const viewports = [
      { name: 'desktop', width: 1280, height: 800 },
      { name: 'mobile', width: 375, height: 667 },
    ];

    const targetPages = [
      '/',
      '/zh/design-guide',
      '/zh/retrofit-index',
      '/zh/sources-confidence',
      '/zh/state-sensing',
      '/zh/dimension-reference',
      '/zh/torque-current-estimate',
    ];

    for (const vp of viewports) {
      const context = await browser.newContext({ viewport: { width: vp.width, height: vp.height } });
      const page = await context.newPage();

      for (const p of targetPages) {
        const consoleErrors = [];
        page.on('console', msg => {
          if (msg.type() === 'error') consoleErrors.push(msg.text());
        });

        const targetUrl = `http://localhost:${PORT}${p}`;
        const response = await page.goto(targetUrl, { waitUntil: 'domcontentloaded' });
        const status = response ? response.status() : 0;

        // Check visible text for unrendered LaTeX markers
        const bodyText = await page.evaluate(() => document.body.innerText || '');
        const hasRawLatex = /(\$\$|\\frac|\\omega|\\approx|\\text|\\cdot|\\pi)/.test(bodyText);

        // Check single H1
        const h1Count = await page.evaluate(() => document.querySelectorAll('h1').length);

        // Check new tab links
        const invalidNewTabLinks = await page.evaluate(() => {
          const links = Array.from(document.querySelectorAll('a[target="_blank"]'));
          return links.filter(a => !a.rel.includes('noopener')).map(a => a.href);
        });

        results.push({
          page: p,
          viewport: vp.name,
          status,
          h1Count,
          hasRawLatex,
          consoleErrors,
          invalidNewTabLinksCount: invalidNewTabLinks.length,
        });

        console.log(`[E2E] ${vp.name} ${p} -> Status: ${status}, H1: ${h1Count}, Latex: ${hasRawLatex}, Errors: ${consoleErrors.length}`);
      }
      await context.close();
    }

    writeFileSync('e2e-report/summary.json', JSON.stringify(results, null, 2));
    console.log('E2E Browser testing complete. Report saved to e2e-report/summary.json');
  } catch (err) {
    console.error('E2E Browser test failure:', err.message || err);
    process.exitCode = 1;
  } finally {
    if (browser) await browser.close();
    server.close();
  }
});
