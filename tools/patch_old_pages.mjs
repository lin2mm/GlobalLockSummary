import fs from 'node:fs';
import path from 'node:path';

const siteDir = '_site';
const oldPages = [
  { file: "_site/adapters.html", zh: "/zh/adapters" },
  { file: "_site/adjacent-products.html", zh: "/zh/adjacent-products" },
  { file: "_site/bestseller-matrix.html", zh: "/zh/bestseller-matrix" },
  { file: "_site/competitors.html", zh: "/zh/competitors" },
  { file: "_site/categories/europe5.html", zh: "/zh/categories/europe5" },
  { file: "_site/categories/na.html", zh: "/zh/categories/na" },
  { file: "_site/categories/uk-anz.html", zh: "/zh/categories/uk-anz" },
  { file: "_site/categories/latam.html", zh: "/zh/categories/latam" },
  { file: "_site/categories/gcc.html", zh: "/zh/categories/gcc" },
  { file: "_site/categories/jp-kr.html", zh: "/zh/categories/jp-kr" },
  { file: "_site/categories/sea.html", zh: "/zh/categories/sea" },
  { file: "_site/categories/af-sa.html", zh: "/zh/categories/af-sa" }
];

for (const item of oldPages) {
  if (fs.existsSync(item.file)) {
    let content = fs.readFileSync(item.file, 'utf8');
    
    // Add canonical link
    if (!content.includes('<link rel="canonical"')) {
      content = content.replace('</head>', `  <link rel="canonical" href="${item.zh}">\n</head>`);
    }
    
    // Add banner at top of main or body
    const banner = `\n<div class="wrap" style="margin: 12px auto; padding: 10px 16px; background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 6px; font-size: 0.85rem; color: #1e40af;">
  ℹ️ <strong>新版页面提示：</strong>当前页面为历史根路径入口。建议查阅完整双语新版页面：<a href="${item.zh}" style="font-weight: 700; color: #2563eb; text-decoration: underline;">${item.zh} →</a>
</div>\n`;

    if (!content.includes('新版页面提示')) {
      content = content.replace('<main id="main"', `${banner}<main id="main"`);
      fs.writeFileSync(item.file, content, 'utf8');
      console.log('Injected banner and canonical into:', item.file);
    }
  }
}
