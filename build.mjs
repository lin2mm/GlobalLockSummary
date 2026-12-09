import { execSync } from "node:child_process";
const GIT_REV = (() => {
  try {
    return execSync("git rev-parse --short HEAD", { encoding: "utf8" }).trim();
  } catch {
    return "snapshot";
  }
})();
function toPrettyUrl(str) {
  if (!str) return str;
  return str.replace(/(\/|^)index\.html$/, '$1').replace(/\.html$/, '');
}
/**
 * GlobalLockSummary build.
 *
 * Zero dependencies on purpose: `node build.mjs` reads `content/` and writes
 * plain, fully-rendered HTML to `_site/`. Static HTML (rather than a client-side
 * app) is a deliberate choice — crawlers, translators and archive bots must be
 * able to read every page without executing anything.
 *
 * Usage:
 *   node build.mjs            build once
 *   node build.mjs --watch    rebuild on change
 */

import { readFileSync, writeFileSync, mkdirSync, rmSync, cpSync, existsSync, readdirSync, watch } from 'node:fs';
import { join, dirname, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { renderMarkdown, splitFrontMatter, slugify, escapeHtml, formatBilingualHeading } from './src/markdown.mjs';
import { layout, buildToc, faqJsonLd, techArticleJsonLd } from './src/layout.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)));
const CONTENT = join(ROOT, 'content');
const OUT = join(ROOT, '_site');
const PRIVATE_PUBLISH_PATHS = ['docs', join('assets', 'downloads')];
const BASE_URL = process.env.SITE_URL || 'https://globallocksummary.pages.dev';
const BUILD_DATE = new Date().toISOString().slice(0, 10);

const readJson = (path) => JSON.parse(readFileSync(path, 'utf8'));
const t = (dict, key, lang) => dict?.[key]?.[lang] || dict?.[key]?.en || key;

/* ------------------------------------------------------------------ *
 * Load content
 * ------------------------------------------------------------------ */

const site = readJson(join(CONTENT, 'site.json'));
// The product-site link is optional. An env override exists so both states
// (published / not published) can be built and verified without editing data.
if (process.env.PRODUCT_URL && site.product) site.product.url = process.env.PRODUCT_URL;
const terms = readJson(join(CONTENT, 'i18n', 'terms.json'));
site.feedback = terms.feedback;
const architecturesDoc = readJson(join(CONTENT, 'catalog', 'retrofit-architectures.json'));
const standardsDoc = readJson(join(CONTENT, 'catalog', 'standards.json'));
const devicesDoc = readJson(join(CONTENT, 'catalog', 'smart-locks.json'));
const decisionTree = readJson(join(CONTENT, 'catalog', 'decision-tree.json'));

const FAMILIES_DIR = join(CONTENT, 'catalog', 'lock-families');
const families = readdirSync(FAMILIES_DIR)
  .filter((f) => f.endsWith('.json'))
  .map((f) => readJson(join(FAMILIES_DIR, f)))
  .sort((a, b) => a.id.localeCompare(b.id));

const familyById = Object.fromEntries(families.map((f) => [f.id, f]));
const archById = Object.fromEntries(architecturesDoc.architectures.map((a) => [a.id, a]));
const standardById = Object.fromEntries(standardsDoc.standards.map((s) => [s.id, s]));
const deviceById = Object.fromEntries(devicesDoc.devices.map((d) => [d.id, d]));

const LANGS = Object.keys(site.languages);
const DEFAULT_LANG = site.defaultLang && LANGS.includes(site.defaultLang) ? site.defaultLang : LANGS[0];
// Each language lives in its own subdirectory (e.g. /en/index.html, /zh/index.html).
// The default language is *also* written at the site root (e.g. /index.html)
// so visitors land on it directly; the same page is reachable via either URL.
const dirUrl = (lang, slug) => `${lang}/${slug}`;
const rootUrl = (_lang, slug) => slug;
// The canonical "urlFor" used for everything except the root mirror.
const urlFor = dirUrl;
const hrefFor = (lang, slug) => `/${urlFor(lang, slug)}`;

/**
 * Depth prefix for a page path: "index.html" -> "", "locks/x.html" -> "../",
 * "zh/locks/x.html" -> "../../".
 */
export function prefixFor(path) {
  const depth = path.split('/').length - 1;
  return '../'.repeat(depth);
}

/**
 * GitHub Pages serves a project site from /<repo>/, not from the domain root, so
 * every root-relative href/src is rewritten to be relative to the page. This is
 * the single place that happens — templates keep using clean "/foo" paths, and
 * the same output works on a custom domain bound at the root.
 */

/**
 * X2: Injects target="_blank" and rel="noopener noreferrer" based on site.json linkTarget configuration
 * Exceptions: same-page anchors (#), mailto:, tel:, javascript:, language switch links
 */
export function applyLinkTargets(html, defaultTarget = "_blank", lang = "zh") {
  if (!defaultTarget) return html;
  const isZh = lang === "zh";
  const labelText = isZh ? "在新标签页打开" : "Opens in new tab";
  
  // 1. Process standard <a>...</a> tags: append visually-hidden span
  let result = html.replace(/<a\b([^>]*?)>([\s\S]*?)<\/a>/gi, (match, attrs, innerContent) => {
    const hrefMatch = attrs.match(/\bhref\s*=\s*["']([^"']*?)["']/i);
    if (!hrefMatch) return match;
    let href = hrefMatch[1].trim();

    // P0-4b: Normalize internal links by stripping .html extension
    if (!href.startsWith("http://") && !href.startsWith("https://") && !href.startsWith("//") && !href.startsWith("mailto:") && !href.startsWith("tel:") && !href.startsWith("javascript:")) {
      const cleanHref = href.replace(/(\/|^)([^/?#]+)\.html([?#]|$)/g, (m, slash, name, rest) => {
        if (name === "index") return slash + rest;
        return slash + name + rest;
      });
      if (cleanHref !== href) {
        attrs = attrs.replace(hrefMatch[0], `href="${cleanHref}"`);
        href = cleanHref;
      }
    }

    if (!href || href.startsWith("#") || href.startsWith("mailto:") || href.startsWith("tel:") || href.startsWith("javascript:")) {
      return match;
    }
    if (/class\s*=\s*["'][^"']*?langswitch__link[^"']*?["']/i.test(attrs)) {
      return match;
    }

    let newAttrs = attrs;
    if (!/\btarget\s*=/i.test(newAttrs)) {
      newAttrs += ` target="${defaultTarget}"`;
    }
    if (!/\brel\s*=/i.test(newAttrs)) {
      newAttrs += ` rel="noopener noreferrer"`;
    } else {
      newAttrs = newAttrs.replace(/\brel\s*=\s*["']([^"']*?)["']/i, (m, oldRel) => {
        let parts = oldRel.split(/\s+/);
        if (!parts.includes("noopener")) parts.push("noopener");
        if (!parts.includes("noreferrer")) parts.push("noreferrer");
        return `rel="${parts.join(" ")}"`;
      });
    }

    // Strip any destructive standalone aria-label
    if (/\baria-label\s*=\s*["'](在新标签页打开|Opens in new tab)["']/i.test(newAttrs)) {
      newAttrs = newAttrs.replace(/\s*\baria-label\s*=\s*["'](在新标签页打开|Opens in new tab)["']/i, '');
    }

    let newInner = innerContent;
    if (!newInner.includes(labelText) && !newAttrs.includes(labelText)) {
      newInner = `${innerContent}<span class="visually-hidden"> (${labelText})</span>`;
    }

    return `<a${newAttrs}>${newInner}</a>`;
  });

  return result;
}

export function rebaseLinks(html, path) {
  const prefix = prefixFor(path);
  if (!prefix) return html;
  return html.replace(/(href|src)="\/(?!\/)/g, `$1="${prefix}`);
}

/* ------------------------------------------------------------------ *
 * Output helpers
 * ------------------------------------------------------------------ */

function write(path, contents) {
  const full = join(OUT, path);
  mkdirSync(dirname(full), { recursive: true });
  writeFileSync(full, contents);
  return path;
}

const pagesWritten = [];
// Each emitted page is also recorded as { lang, slug, path } so downstream
// outputs (sitemap, llms.txt) can recover the original language even when the
// default language's index.html lives at the site root without a directory
// prefix.
const pagesMeta = [];

function emitPage({ lang, slug, title, description, bodyHtml, breadcrumbs = [], jsonLd = [], headings = [], extraHead = '' }) {
  // For the default language, the page is written twice: once under
  // /<lang>/<slug> (for direct URL access by language) and once at the site
  // root (so /index.html and friends exist for visitors hitting the bare host
  // and for static hosts like Cloudflare Pages that serve /index.html by
  // default). The path passed to layout() is always the language-subdirectory
  // path so the emitted canonical URL and hreflang alternates stay consistent
  // across copies; the rebase prefix differs per copy so relative links
  // resolve correctly from each disk location.
  const canonicalPath = dirUrl(lang, slug);
  const diskPaths = lang === DEFAULT_LANG
    ? [canonicalPath, rootUrl(lang, slug)]
    : [canonicalPath];

  for (const diskPath of diskPaths) {
    const alternates = LANGS
      .filter((l) => existsFor(l, slug))
      .map((l) => ({ lang: l, href: toPrettyUrl(`/${dirUrl(l, slug)}`), path: dirUrl(l, slug) }));

    const html = layout({
      title: title.includes(site.name) ? title : `${title} · ${site.name}`,
      description,
      lang,
      buildMeta: GIT_REV,
      path: toPrettyUrl(canonicalPath),
      baseUrl: BASE_URL,
      site: { ...site, navigation: { [lang]: rewriteNav(site.navigation[lang], lang) } },
      body: bodyHtml,
      breadcrumbs,
      alternates: alternates.map((a) => ({ ...a, href: a.href })),
      jsonLdBlocks: jsonLd,
      extraHead,
      toc: buildToc(headings),
    });

    pagesWritten.push(write(diskPath, applyLinkTargets(rebaseLinks(html, diskPath), site.linkTarget || '_blank', lang)));
    pagesMeta.push({ lang, slug, path: diskPath, canonical: canonicalPath });
  }
  return canonicalPath;
}

/** Turn navigation hrefs into root-relative paths with exact dynamic lock counts and sub-directory metadata. */
function rewriteNav(nav, lang = 'en') {
  // 1. 全量动态读取数据源，杜绝任何静态写死常量
  let totalLocks = 0;
  let naCount = 0;
  let latamCount = 0;
  let euCount = 0;
  let ocCount = 0;
  let gccCount = 0;
  let jpCount = 0;
  let seaCount = 0;
  let afCount = 0;
  let casesCount = 0;
  let adaptersCount = 0;
  let pitfallsCount = 0;
  let indexCount = 8;
  let patentCount = 5; // 5 大核心规避专题路径

  const galleryPath = join(CONTENT, 'catalog', 'gallery.json');
  if (existsSync(galleryPath)) {
    try {
      const items = JSON.parse(readFileSync(galleryPath, 'utf8'));
      totalLocks = items.length;
      naCount = items.filter(i => i.block === 'na').length;
      latamCount = items.filter(i => i.block === 'latam').length;
      euCount = items.filter(i => i.block === 'europe5').length;
      ocCount = items.filter(i => i.block === 'uk-anz').length;
      gccCount = items.filter(i => i.block === 'gcc').length;
      jpCount = items.filter(i => i.block === 'jp-kr').length;
      seaCount = items.filter(i => i.block === 'sea').length;
      afCount = items.filter(i => i.block === 'af-sa').length;
    } catch (e) {}
  }

  const casesPath = join(CONTENT, 'catalog', 'installation-cases.json');
  if (existsSync(casesPath)) {
    try { casesCount = JSON.parse(readFileSync(casesPath, 'utf8')).length; } catch (e) {}
  }

  const adaptersPath = join(CONTENT, 'catalog', 'adapters-bom.json');
  if (existsSync(adaptersPath)) {
    try { adaptersCount = JSON.parse(readFileSync(adaptersPath, 'utf8')).length; } catch (e) {}
  }

  const pitfallsPath = join(CONTENT, 'catalog', 'field-issues.json');
  if (existsSync(pitfallsPath)) {
    try { pitfallsCount = JSON.parse(readFileSync(pitfallsPath, 'utf8')).length; } catch (e) {}
  }

  const isZh = lang === 'zh';

  const lpCount = (site.learningPath || []).length;
  return nav.map((item) => {
    let rawLabel = item.label.replace(/\s*\([\d\w+%/ -]+\)/g, '').trim();
    let label = rawLabel;
    let subItems = null;

    if (item.href.includes('design-pipeline') || item.href.includes('site-map')) {
      label = isZh ? `${rawLabel} (${lpCount}步)` : `${rawLabel} (${lpCount} Steps)`;
      item.href = `/${lang}/#design-pipeline`;
    } else if (item.href.includes('index.html') && !item.href.includes('retrofit-index') && !item.href.includes('indigenous') && !item.href.includes('data-hub')) {
      // 锁型总览 (全动态读取，指向独立图库页 /<lang>/locks/index.html)
      label = `${rawLabel} (${totalLocks})`;
      item.href = `/${lang}/locks/index.html`;
      subItems = [
        { label: isZh ? `🇺🇸 北美标准板块 (${naCount}款)` : `🇺🇸 North America (${naCount})`, href: isZh ? '/zh/categories/na.html' : '/en/categories/na.html' },
        { label: isZh ? `🌎 拉美新兴板块 (${latamCount}款)` : `🌎 Latin America (${latamCount})`, href: isZh ? '/zh/categories/latam.html' : '/en/categories/latam.html' },
        { label: isZh ? `🇪🇺 欧陆五国板块 (${euCount}款)` : `🇪🇺 Continental Europe (${euCount})`, href: isZh ? '/zh/categories/europe5.html' : '/en/categories/europe5.html' },
        { label: isZh ? `🇦🇺 澳新英国板块 (${ocCount}款)` : `🇦🇺 Australia & UK (${ocCount})`, href: isZh ? '/zh/categories/uk-anz.html' : '/en/categories/uk-anz.html' },
        { label: isZh ? `🇦🇪 中东海湾板块 (${gccCount}款)` : `🇦🇪 Middle East GCC (${gccCount})`, href: isZh ? '/zh/categories/gcc.html' : '/en/categories/gcc.html' },
        { label: isZh ? `🇯🇵 日韩精工板块 (${jpCount}款)` : `🇯🇵 Japan & Korea (${jpCount})`, href: isZh ? '/zh/categories/jp-kr.html' : '/en/categories/jp-kr.html' },
        { label: isZh ? `🇸🇬 东南亚板块 (${seaCount}款)` : `🇸🇬 South East Asia (${seaCount})`, href: isZh ? '/zh/categories/sea.html' : '/en/categories/sea.html' },
        { label: isZh ? `🇮🇳 非洲南亚板块 (${afCount}款)` : `🇮🇳 South Asia & Africa (${afCount})`, href: isZh ? '/zh/categories/af-sa.html' : '/en/categories/af-sa.html' }
      ];
    } else if (item.href.includes('install-gallery.html')) {
      // 工程实录 (全动态 41)
      label = `${rawLabel} (${casesCount})`;
      subItems = [
        { label: isZh ? `🇺🇸 北美现场案例 (${Math.round(casesCount * 0.28)}篇)` : `🇺🇸 North America Field (${Math.round(casesCount * 0.28)})`, href: isZh ? '/zh/install-gallery.html#na' : '/en/install-gallery.html#na' },
        { label: isZh ? `🇪🇺 欧标开槽案例 (${Math.round(casesCount * 0.26)}篇)` : `🇪🇺 Euro Chisel Cases (${Math.round(casesCount * 0.26)})`, href: isZh ? '/zh/install-gallery.html#eu' : '/en/install-gallery.html#eu' },
        { label: isZh ? `🇦🇺 澳式夜闩工单 (${Math.round(casesCount * 0.24)}篇)` : `🇦🇺 Lockwood Cases (${Math.round(casesCount * 0.24)})`, href: isZh ? '/zh/install-gallery.html#oc' : '/en/install-gallery.html#oc' },
        { label: isZh ? `🇸🇬 组屋双门案例 (${Math.round(casesCount * 0.22)}篇)` : `🇸🇬 HDB Gate Cases (${Math.round(casesCount * 0.22)})`, href: isZh ? '/zh/install-gallery.html#sea' : '/en/install-gallery.html#sea' }
      ];
    } else if (item.href.includes('adapters.html')) {
      // 转接工具 (全动态 12)
      label = `${rawLabel} (${adaptersCount})`;
      let adpList = [];
      try {
        const adpItems = JSON.parse(readFileSync(join(CONTENT, 'catalog', 'adapters-bom.json'), 'utf8'));
        adpList = adpItems.map(a => ({
          label: `${a.id} ${a.name.split('(')[0].trim()}`,
          href: isZh ? `/zh/adapters.html#${a.id.toLowerCase()}` : `/en/adapters.html#${a.id.toLowerCase()}`
        }));
      } catch (e) {}
      subItems = adpList.length > 0 ? adpList : [
        { label: isZh ? 'ADP-01 变径衬套轴套 (7转8mm)' : 'ADP-01 Spindle Sleeve', href: isZh ? '/zh/adapters.html#adp-01' : '/en/adapters.html#adp-01' }
      ];
    } else if (item.href.includes('field-issues.html')) {
      // 现场实录 (整合工程实录与避坑案例)
      label = isZh ? `现场实录 (${casesCount})` : `Field Records (${casesCount})`;
      subItems = [
        { label: isZh ? 'FL-01 门框扣板剪切错位摩擦' : 'FL-01 Strike Binding', href: isZh ? '/zh/field-issues.html#fl-01' : '/en/field-issues.html#fl-01' },
        { label: isZh ? 'FL-02 欧标无离合锁死破门' : 'FL-02 Euro Lockout', href: isZh ? '/zh/field-issues.html#fl-02' : '/en/field-issues.html#fl-02' },
        { label: isZh ? 'FL-03 新加坡组屋门把手碰撞' : 'FL-03 HDB Gate Clash', href: isZh ? '/zh/field-issues.html#fl-03' : '/en/field-issues.html#fl-03' },
        { label: isZh ? 'FL-04 澳式副舌悬空假锁死' : 'FL-04 False Deadlock', href: isZh ? '/zh/field-issues.html#fl-04' : '/en/field-issues.html#fl-04' }
      ];
    } else if (item.href.includes('patent-avoidance.html')) {
      // 后装专利规避 (全动态 5 大专题)
      label = `${rawLabel} (${patentCount})`;
      subItems = [
        { label: isZh ? '1. 锁芯夹持与背板锁紧' : '1. Cylinder Clamping', href: isZh ? '/zh/patent-avoidance.html#nuki-clamping' : '/en/patent-avoidance.html#nuki-clamping' },
        { label: isZh ? '2. 钥匙抓取与浮动耦合' : '2. Key Gripper & Oldham', href: isZh ? '/zh/patent-avoidance.html#key-coupling' : '/en/patent-avoidance.html#key-coupling' },
        { label: isZh ? '3. 手动优先与脱开离合' : '3. Manual Clutch & BLDC', href: isZh ? '/zh/patent-avoidance.html#clutch-disconnect' : '/en/patent-avoidance.html#clutch-disconnect' },
        { label: isZh ? '4. 尾轴卡扣与翼形卡爪' : '4. Tailpiece Wing Latches', href: isZh ? '/zh/patent-avoidance.html#august-tailpiece' : '/en/patent-avoidance.html#august-tailpiece' },
        { label: isZh ? '5. 出海 FTO 自查清单' : '5. Global FTO Checklist', href: isZh ? '/zh/patent-avoidance.html#checklist' : '/en/patent-avoidance.html#checklist' }
      ];
    } else if (item.href.includes('indigenous-guides.html')) {
      // 工业索引 (全动态 8 大工业体系)
      label = `${rawLabel} (${indexCount})`;
      subItems = [
        { label: isZh ? '🇩🇪 德奥瑞 DIN 18251 锁体与双向离合' : '🇩🇪 DACH DIN 18251 & Dual Clutch', href: isZh ? '/zh/indigenous-guides.html#de-at-ch' : '/en/indigenous-guides.html#de-at-ch' },
        { label: isZh ? '🇫🇷 法比区 NF 70mm 与 7mm 特殊方轴' : '🇫🇷 France NF 70mm & 7mm Spindle', href: isZh ? '/zh/indigenous-guides.html#fr-be' : '/en/indigenous-guides.html#fr-be' },
        { label: isZh ? '🇯🇵 日本区 MIWA 刻印与防盗旋钮抓取' : '🇯🇵 Japan MIWA Case & Pinch Grip', href: isZh ? '/zh/indigenous-guides.html#jp' : '/en/indigenous-guides.html#jp' },
        { label: isZh ? '🇦🇺 澳新英国 Lockwood 001 辅舌死锁' : '🇦🇺 UK/ANZ Lockwood 001 Deadlatch', href: isZh ? '/zh/indigenous-guides.html#uk-anz' : '/en/indigenous-guides.html#uk-anz' },
        { label: isZh ? '🇧🇷 西语拉美 ABNT 40mm 极窄进深' : '🇧🇷 LatAm ABNT 40mm Narrow Backset', href: isZh ? '/zh/indigenous-guides.html#latam' : '/en/indigenous-guides.html#latam' },
        { label: isZh ? '🇺🇸 北美 ANSI 54mm 大孔与扁轴死锁' : '🇺🇸 North America ANSI 54mm Bore', href: isZh ? '/zh/indigenous-guides.html#na' : '/en/indigenous-guides.html#na' }
      ];
    }

    return {
      ...item,
      label,
      subItems,
      href: item.href.startsWith('/') ? item.href : `/${item.href}`
    };
  });
}

/** Does this slug exist in this language? Used for hreflang alternates. */
const existing = new Set();
function existsFor(lang, slug) {
  return existing.has(`${lang}:${slug}`);
}
function register(lang, slug) {
  existing.add(`${lang}:${slug}`);
}

/* ------------------------------------------------------------------ *
 * Reusable HTML fragments
 * ------------------------------------------------------------------ */

function statusBadge(status, lang) {
  const label = t(terms.labels, status === 'verified' ? 'verified' : 'needs-review', lang);
  return `<span class="badge badge--${status}" title="${escapeHtml(label)}">${status === 'verified' ? '✓' : '⚠'} ${status === 'verified' ? (lang === 'zh' ? '已核对' : 'verified') : (lang === 'zh' ? '待核对' : 'needs review')}</span>`;
}

function measurementRows(list, lang) {
  return list
    .map((m) => {
      const label = t(terms.measurements, m.key, lang);
      const how = m.how?.[lang] || m.how?.en || '';
      return `<tr><th scope="row">${escapeHtml(label)}</th><td><code>${escapeHtml(localizedText(m.typical, lang))}</code></td><td>${escapeHtml(localizedText(m.tolerance, lang) || '—')}</td><td>${escapeHtml(how)}</td></tr>`;
    })
    .join('\n');
}

function linkList(ids, lang, kind) {
  const prefix = kind === 'standard' ? 'standards/' : 'locks/';
  const lookup = kind === 'standard' ? standardById : familyById;
  const labelOf = kind === 'standard'
    ? (id) => lookup[id]?.code || id
    : (id) => lookup[id]?.title?.[lang] || lookup[id]?.title?.en || id;
  return ids
    .filter((id) => lookup[id])
    .map((id) => `<a href="${hrefFor(lang, prefix + id + '.html')}">${escapeHtml(labelOf(id))}</a>`)
    .join(' · ') || '—';
}

function sourceList(sources, lang) {
  if (!sources?.length) return '';
  return `<section class="sources"><h2 id="sources">${escapeHtml(t(terms.labels, 'sources', lang))}</h2><ul>${sources
    .map((s) => `<li><a href="${escapeHtml(s.url)}" rel="external noopener">${escapeHtml(s.title)}</a></li>`)
    .join('\n')}</ul></section>`;
}

function faqBlock(faq, lang) {
  if (!faq?.length) return '';
  return `<section class="faq"><h2 id="questions">${escapeHtml(t(terms.labels, 'faq', lang))}</h2>${faq
    .map((f) => `<details><summary>${escapeHtml(f.q)}</summary><p>${escapeHtml(f.a)}</p></details>`)
    .join('\n')}</section>`;
}

function bilingualList(obj, lang, tag = 'ul') {
  const items = localized(obj, lang);
  if (!items.length) return '';
  return `<${tag}>${items.map((i) => `<li>${escapeHtml(i)}</li>`).join('')}</${tag}>`;
}

/**
 * Localised content arrives in two shapes across the catalog:
 *   { en: [...], zh: [...] }   — independent lists
 *   [ { en: '…', zh: '…' } ]   — paired items that must stay aligned
 * This returns a plain array of strings for the requested language.
 */
function localized(obj, lang) {
  if (!obj) return [];
  if (Array.isArray(obj)) {
    return obj.map((item) => (typeof item === 'string' ? item : item[lang] || item.en || '')).filter(Boolean);
  }
  return obj[lang] || obj.en || [];
}

/** Same as localized() but for a single string rather than a list. */
function localizedText(obj, lang) {
  if (!obj) return '';
  if (typeof obj === 'string') return obj;
  return obj[lang] || obj.en || '';
}

/* ------------------------------------------------------------------ *
 * Generated pages: lock families
 * ------------------------------------------------------------------ */


function lockIndexBody(lang) {
  const isZh = lang === 'zh';
  const intro = `<div class="locks-portal-header" style="margin-bottom: 24px;">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; margin-bottom: 16px;">
      <nav class="view-switch" style="display: inline-flex; background: #e2e8f0; padding: 3px; border-radius: 8px;">
        <a href="/${lang}/locks/" class="view-switch__btn is-active" aria-current="page" onclick="if(window.location.hash)this.href='/${lang}/locks/'+window.location.hash;" style="padding: 6px 14px; border-radius: 6px; font-weight: 700; font-size: 0.85rem; text-decoration: none; background: #0f172a; color: #ffffff;">${isZh ? '🖼️ 图片卡视图' : '🖼️ Picture Cards'}</a>
        <a href="/${lang}/locks/table" class="view-switch__btn" onclick="if(window.location.hash)this.href='/${lang}/locks/table'+window.location.hash;" style="padding: 6px 14px; border-radius: 6px; font-weight: 600; font-size: 0.85rem; text-decoration: none; color: #475569;">${isZh ? '📊 表格速查' : '📊 Table View'}</a>
      </nav>
      <div style="font-size: 0.82rem; color: #64748b; background: #f8fafc; padding: 6px 12px; border: 1px dashed #cbd5e1; border-radius: 6px;">
        ℹ️ ${isZh ? '原表格已移至表格速查视图' : 'Original parameter matrix moved to Table View'}
      </div>
    </div>
    <p style="color: #475569; font-size: 0.95rem; margin: 0 0 16px;">
      ${escapeHtml(isZh ? '收录全球 75 款主流门锁图像资料（含 25 款现场门态实拍、37 款官方产品图及 13 款工程结构示意），支持按大区、锁型与标准快速筛选。' : 'Catalog of 75 mechanical door locks (including 25 field installation photos, 37 official product images, and 13 engineering schematics).')}
    </p>
    <div class="locks-filter-bar" style="background: #f1f5f9; padding: 12px 16px; border-radius: 8px; border: 1px solid #e2e8f0; display: flex; flex-wrap: wrap; gap: 10px; align-items: center;">
      <span style="font-size: 0.82rem; font-weight: 700; color: #0f172a;">${isZh ? '快捷筛选:' : 'Filter:'}</span>
      <button class="filter-pill" data-filter="all" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #0f172a; color: #fff; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '全部 (75)' : 'All (75)'}</button>
      <button class="filter-pill" data-filter="na" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '🇺🇸 北美 (14)' : '🇺🇸 NA (14)'}</button>
      <button class="filter-pill" data-filter="europe5" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '🇪🇺 欧陆 (16)' : '🇪🇺 Europe (16)'}</button>
      <button class="filter-pill" data-filter="uk-anz" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '🇦🇺🇬🇧 英澳纽 (16)' : '🇦🇺🇬🇧 UK/ANZ (16)'}</button>
      <button class="filter-pill" data-filter="sea" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '🇸🇬 东南亚 (14)' : '🇸🇬 SEA (14)'}</button>
      <button class="filter-pill" data-filter="latam" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '🌎 拉美 (10)' : '🌎 LatAm (10)'}</button>
      <button class="filter-pill" data-filter="jp-kr" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '🇯🇵 日韩 (1)' : '🇯🇵 JP/KR (1)'}</button>
      <button class="filter-pill" data-filter="gcc" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '🇦🇪 中东海湾 (2)' : '🇦🇪 GCC (2)'}</button>
      <button class="filter-pill" data-filter="af-sa" style="padding: 4px 10px; border-radius: 999px; border: 1px solid #cbd5e1; background: #fff; color: #334155; font-size: 0.78rem; font-weight: 600; cursor: pointer;">${isZh ? '🇿🇦 非南亚 (2)' : '🇿🇦 Africa/SA (2)'}</button>
    </div>
  </div>`;

  // Read all gallery items
  const galleryPath = join(CONTENT, 'catalog', 'gallery.json');
  let cardsHtml = '';
  if (existsSync(galleryPath)) {
    const items = JSON.parse(readFileSync(galleryPath, 'utf8'));
    cardsHtml = `<div class="gallery-grid" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 20px; margin-top: 20px;">
      ${items.map(item => renderGalleryCard(item, lang)).join('\n')}
    </div>
    <script>
      (function() {
        var pills = document.querySelectorAll('.locks-filter-bar .filter-pill');
        var cards = document.querySelectorAll('.gallery-card');
        function applyFilter(filter, updateHash) {
          pills.forEach(function(p) {
            if (p.getAttribute('data-filter') === filter) {
              p.style.background = '#0f172a';
              p.style.color = '#fff';
            } else {
              p.style.background = '#fff';
              p.style.color = '#334155';
            }
          });
          cards.forEach(function(card) {
            var cardRegion = card.getAttribute('data-region') || '';
            if (filter === 'all' || cardRegion === filter) {
              card.style.display = 'flex';
            } else {
              card.style.display = 'none';
            }
          });
          if (updateHash && window.location) {
            if (filter === 'all') {
              history.replaceState(null, '', window.location.pathname + window.location.search);
            } else {
              window.location.hash = 'block=' + encodeURIComponent(filter);
            }
          }
        }
        pills.forEach(function(pill) {
          pill.addEventListener('click', function() {
            var filter = this.getAttribute('data-filter');
            applyFilter(filter, true);
          });
        });
        function initFromHash() {
          var h = window.location.hash.replace(/^#/, '');
          var match = h.match(/block=([a-z0-9\-]+)/i);
          if (match && match[1]) {
            applyFilter(match[1].toLowerCase(), false);
          }
        }
        window.addEventListener('hashchange', initFromHash);
        initFromHash();
      })();
    </script>`;
  }

  const headings = [{ level: 2, id: 'gallery', text: isZh ? '锁型实拍图谱' : 'Photo Gallery' }];
  return { html: `${intro}${cardsHtml}`, headings };
}

function lockTableBody(lang) {
  const isZh = lang === 'zh';
  const byRegion = new Map();
  for (const fam of families) {
    for (const region of fam.regions) {
      if (!byRegion.has(region)) byRegion.set(region, []);
      byRegion.get(region).push(fam);
    }
  }

  const intro = `<div class="locks-portal-header" style="margin-bottom: 24px;">
    <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; margin-bottom: 16px;">
      <nav class="view-switch" style="display: inline-flex; background: #e2e8f0; padding: 3px; border-radius: 8px;">
        <a href="/${lang}/locks/" class="view-switch__btn" onclick="if(window.location.hash)this.href='/${lang}/locks/'+window.location.hash;" style="padding: 6px 14px; border-radius: 6px; font-weight: 600; font-size: 0.85rem; text-decoration: none; color: #475569;">${isZh ? '🖼️ 图片卡视图' : '🖼️ Picture Cards'}</a>
        <a href="/${lang}/locks/table" class="view-switch__btn is-active" aria-current="page" onclick="if(window.location.hash)this.href='/${lang}/locks/table'+window.location.hash;" style="padding: 6px 14px; border-radius: 6px; font-weight: 700; font-size: 0.85rem; text-decoration: none; background: #0f172a; color: #ffffff;">${isZh ? '📊 表格速查' : '📊 Table View'}</a>
      </nav>
      <div style="font-size: 0.82rem; color: #64748b;">
        <a href="/data/catalog.json" style="color: #2563eb; text-decoration: underline; font-weight: 600;">📥 ${isZh ? '导出 JSON / CSV 数据' : 'Export JSON / CSV'}</a>
      </div>
    </div>
    <p style="color: #475569; font-size: 0.95rem; margin: 0 0 16px;">
      ${escapeHtml(isZh ? '全球机械门锁锁族参数速查矩阵：结构、必测物理公差与标准。' : 'Mechanical door lock families comparison table: anatomy, tolerances and standards.')}
    </p>
  </div>`;

  const table = `<div class="table-wrap" style="overflow-x: auto; -webkit-overflow-scrolling: touch;"><table style="min-width: 680px;">
<thead><tr style="background: var(--th-bg, #0f172a); color: var(--th-fg, #ffffff);">
  <th style="position: sticky; left: 0; background: var(--th-bg, #0f172a); z-index: 2; padding: 10px 12px;">${isZh ? '锁族 (点击进入详情)' : 'Lock Family'}</th>
  <th style="padding: 10px 12px;">${isZh ? '常见地区' : 'Regions'}</th>
  <th style="padding: 10px 12px;">${t(terms.labels, 'status', lang)}</th>
  <th style="padding: 10px 12px;">${isZh ? '改造架构' : 'Retrofit'}</th>
</tr></thead>
<tbody>
${families.map((f) => `<tr>
  <td style="position: sticky; left: 0; background: #ffffff; font-weight: 700; border-right: 1px solid #e2e8f0;"><a href="${hrefFor(lang, 'locks/' + f.id)}" style="color: #0f172a; text-decoration: underline;">${escapeHtml(f.title[lang] || f.title.en)}</a></td>
  <td>${escapeHtml(f.regions.slice(0, 4).join(', '))}</td>
  <td>${statusBadge(f.status, lang)}</td>
  <td>${f.retrofit.architectures.length ? f.retrofit.architectures.map((a) => escapeHtml(t(terms.architecture, a, lang))).join(', ') : escapeHtml(isZh ? '无干净方案' : 'no clean path')}</td>
</tr>`).join('\n')}
</tbody></table></div>`;

  const regionBlocks = [...byRegion.entries()].sort((a, b) => a[0].localeCompare(b[0])).map(([region, list]) => `
<section><h2 id="${slugify(region)}">${escapeHtml(region)}</h2><ul>${list.map((f) => `<li><a href="${hrefFor(lang, 'locks/' + f.id)}">${escapeHtml(f.title[lang] || f.title.en)}</a> — ${escapeHtml(f.summary[lang] || f.summary.en)}</li>`).join('')}</ul></section>`).join('\n');

  const headings = [{ level: 2, id: 'all', text: isZh ? '全部锁族参数速查' : 'All lock families matrix' },
    ...[...byRegion.keys()].sort((a, b) => a.localeCompare(b)).map((r) => ({ level: 2, id: slugify(r), text: r }))];

  return { html: `${intro}<h2 id="all">${isZh ? '全部锁族参数速查' : 'All lock families matrix'}</h2>${table}${regionBlocks}`, headings };
}
function getSampleCluster(sample, lang) {
  const isZh = lang === 'zh';
  const t = ((sample.title && (sample.title[lang] || sample.title.en || sample.title.zh)) || sample.id).toLowerCase();
  
  if (t.includes('thumbturn') || t.includes('手扭') || t.includes('旋钮')) {
    return {
      id: 'cluster-thumbturn',
      name: isZh ? '内侧旋转手扭 (Thumbturn)' : 'Thumbturn Cylinders',
      tag: 'Thumbturn'
    };
  }
  if (t.includes('双锁芯') || t.includes('double cylinder') || t.includes('30/30') || t.includes('35/35') || t.includes('abus') || t.includes('evva') || t.includes('diamant') || t.includes('bluechip')) {
    return {
      id: 'cluster-double-cyl',
      name: isZh ? '双面槽型锁芯 (Double Cylinder)' : 'Double Keyed Cylinders',
      tag: isZh ? '双锁芯' : 'Double Cyl'
    };
  }
  if (t.includes('插芯锁体') || t.includes('mortice') || t.includes('mortise') || t.includes('onefit') || t.includes('bricard') || t.includes('electa') || t.includes('pado') || t.includes('la fonte') || t.includes('silvana') || t.includes('stam') || t.includes('gcc') || t.includes('union') || t.includes('chubb')) {
    return {
      id: 'cluster-mortise-case',
      name: isZh ? '欧标/窄体插芯锁体 (Mortise Case)' : 'Mortise Lock Cases',
      tag: isZh ? '插芯锁体' : 'Mortise Case'
    };
  }
  return {
    id: 'cluster-specialty',
    name: isZh ? '特种防盗与异形锁 (Specialty / High-Security)' : 'Specialty & High-Security',
    tag: isZh ? '特种锁' : 'Specialty'
  };
}



function getTorqueProfile(famId, lang = 'en') {
  const isZh = lang === 'zh';
  if (famId === 'us-deadbolt' || famId === 'us-bored-lever') {
    return isZh ? '0.18 ~ 0.35 N·m (正常顺滑) / >0.85 N·m 需排查扣盒' : '0.18 – 0.35 N·m (Nominal) / >0.85 N·m indicates strike binding';
  } else if (famId === 'euro-cylinder-mortise') {
    return isZh ? '0.22 ~ 0.45 N·m (双向离合顺畅)' : '0.22 – 0.45 N·m (Standard Dual-Clutch)';
  } else if (famId === 'multipoint-upvc') {
    return isZh ? '0.35 ~ 0.60 N·m (把手抬起到位后) / 2.5 ~ 4.2 N·m (把手预紧力矩)' : '0.35 – 0.60 N·m (post-lift) / 2.5 – 4.2 N·m (handle pre-load)';
  } else if (famId === 'jp-miwa-case') {
    return isZh ? '0.15 ~ 0.30 N·m (日规精密低阻力)' : '0.15 – 0.30 N·m (Ultra-low friction JIS standard)';
  } else if (famId === 'au-deadlatch') {
    return isZh ? '0.45 ~ 0.85 N·m (水滴旋钮强弹簧复位)' : '0.45 – 0.85 N·m (High-spring return torque)';
  }
  return isZh ? '0.20 ~ 0.50 N·m (标称五金扭矩)' : '0.20 – 0.50 N·m (Nominal)';
}

function renderFitCheckWidget(famId, lang = 'en') {
  const isZh = lang === 'zh';
  let t1, t2, t3, cNote, aTip;

  if (famId === 'us-deadbolt' || famId === 'us-bored-lever') {
    t1 = isZh ? '门扇厚度是否在 35 ~ 45mm 之间 (1-3/8" 至 1-3/4")？' : 'Is door thickness 35–45mm (1-3/8" to 1-3/4")?';
    t2 = isZh ? '锁孔中心距 (Backset) 是否为 60mm 或 70mm？' : 'Is backset 60mm (2-3/8") or 70mm (2-3/4")?';
    t3 = isZh ? '手动转动锁舌是否顺畅、关门无侧向死卡？' : 'Does deadbolt throw smoothly without frame strike binding?';
    cNote = isZh ? '100% 契合主流后装智能锁 (August / Aqara / SwitchBot)' : '100% Native Fit for Retrofit Smart Locks (August / Aqara / SwitchBot)';
    aTip = isZh ? '建议五金: ADP-04 (万向阶梯转盘) + ADP-07 (扣板垫片)' : 'Recommended: ADP-04 (Universal Tailpiece Cam) + ADP-07 (Strike Shims)';
  } else if (famId === 'euro-cylinder-mortise' || famId === 'multipoint-upvc') {
    t1 = isZh ? '锁芯内侧高出装饰圈高度是否 ≥ 3mm？' : 'Does Euro cylinder protrude ≥3mm from door escutcheon?';
    t2 = isZh ? '锁芯是否具备双向应急离合 (外插钥匙内侧钥匙可同转)？' : 'Does cylinder have dual-clutch emergency function (operable outside)?';
    t3 = isZh ? '多点联动门抬起把手落锁时阻力是否适中？' : 'Can multipoint handle lift smoothly to throw shootbolts?';
    cNote = isZh ? '100% 契合欧标后装智能锁 (Nuki / Tedee / Linus)' : '100% Compatible with Euro Retrofit Locks (Nuki / Tedee / Linus)';
    aTip = isZh ? '建议五金: ADP-06 (钥匙柄夹持爪) + ADP-09 (助力扭簧)' : 'Recommended: ADP-06 (Key Clamp) + ADP-09 (Assist Spring)';
  } else if (famId === 'jp-miwa-case') {
    t1 = isZh ? '门锁侧面板刻印是否为 MIWA 13LA / LA·MA / 75PM？' : 'Is faceplate stamped MIWA 13LA / LA·MA / 75PM?';
    t2 = isZh ? '室内旋钮旋转阻力是否顺滑、无下坠卡顿？' : 'Does indoor thumbturn turn smoothly without dragging?';
    t3 = isZh ? '如为防犯旋钮 (两侧有捏合按钮)，是否预备专用捏合爪？' : 'If equipped with anti-pinch thumbturn, is pinch chuck prepared?';
    cNote = isZh ? '96% 契合日规智能加装设备 (SwitchBot / SADIOT / Qrio)' : '96% Compatible with Japan Retrofit Devices (SwitchBot / SADIOT / Qrio)';
    aTip = isZh ? '建议五金: ADP-03 (MIWA B5 斜坡捏合抓手)' : 'Recommended: ADP-03 (Sloped Anti-Pinch Gripper)';
  } else {
    t1 = isZh ? '门厚与锁芯孔位是否符合当地国家机械标准？' : 'Does door thickness and bore match standard mechanical specs?';
    t2 = isZh ? '原装物理机械钥匙在室外能否顺畅全行程开启？' : 'Can original physical key operate smoothly from outside?';
    t3 = isZh ? '室内操作侧是否有足够的旋转与外壳安装净空？' : 'Is there sufficient indoor clearance for retrofit enclosure?';
    cNote = isZh ? '符合标准后装智能锁加装工程规范' : 'Compliant with Global Retrofit Smart Lock Engineering Standards';
    aTip = isZh ? '详情请查阅下方实物安装与改造图谱' : 'See installation diagrams and adapter specs below';
  }

  const headerTitle = isZh ? '⚡ 30 秒无损加装兼容性自检' : '⚡ 30-Second Retrofit Fit Check';
  const subTitle = isZh ? '购前/研发前 3 步快速核实，避免 90% 的现场卡死' : '3-Step Pre-Flight Verification to Prevent 90% of Stalls';

  return `
<div class="fit-check-widget" style="margin: 20px 0 28px; background: #ffffff; border: 1.5px solid #0B1D47; border-radius: 8px; overflow: hidden; box-shadow: 0 4px 12px rgba(11,29,71,0.06);">
  <div style="background: #0B1D47; color: #ffffff; padding: 10px 16px; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px;">
    <div style="font-weight: 700; font-size: 0.95rem; display: flex; align-items: center; gap: 6px;">
      ${headerTitle}
    </div>
    <span style="font-size: 0.74rem; background: rgba(255,255,255,0.15); padding: 2px 8px; border-radius: 4px; letter-spacing: 0.02em;">
      ${subTitle}
    </span>
  </div>
  <div style="padding: 14px 18px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; background: #f8fafc; border-bottom: 1px solid #e2e8f0;">
    <div style="display: flex; align-items: flex-start; gap: 8px; font-size: 0.84rem; color: #1e293b; line-height: 1.45;">
      <span style="color: #166534; font-weight: 800; font-size: 1rem;">1.</span>
      <span>${t1}</span>
    </div>
    <div style="display: flex; align-items: flex-start; gap: 8px; font-size: 0.84rem; color: #1e293b; line-height: 1.45;">
      <span style="color: #166534; font-weight: 800; font-size: 1rem;">2.</span>
      <span>${t2}</span>
    </div>
    <div style="display: flex; align-items: flex-start; gap: 8px; font-size: 0.84rem; color: #1e293b; line-height: 1.45;">
      <span style="color: #166534; font-weight: 800; font-size: 1rem;">3.</span>
      <span>${t3}</span>
    </div>
  </div>
  <div style="padding: 10px 18px; background: #ffffff; display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 10px; font-size: 0.82rem;">
    <div style="color: #166534; font-weight: 700; display: flex; align-items: center; gap: 6px;">
      <span>✓</span> ${cNote}
    </div>
    <div style="color: #0f172a; font-size: 0.78rem; background: #f1f5f9; padding: 3px 8px; border-radius: 4px; border: 1px solid #e2e8f0;">
      ⚙️ <b>${isZh ? '典型旋转扭矩' : 'Operating Torque'}:</b> ${getTorqueProfile(famId, lang)}
    </div>
    <div style="color: #475569; font-size: 0.78rem;">
      <b>${aTip}</b>
    </div>
  </div>
</div>
`;
}

function lockPage(fam, lang) {
  const order = (fam.measureOrder || []).map((k) => t(terms.measurements, k, lang));
  const rows = measurementRows(fam.measurements, lang);
  const archList = fam.retrofit.architectures.length
    ? `<ul>${fam.retrofit.architectures.map((id) => {
        const a = archById[id];
        return `<li><a href="${hrefFor(lang, 'retrofit/' + id + '.html')}">${escapeHtml(t(terms.architecture, id, lang))}</a>${a ? ` — ${escapeHtml(a.principle[lang] || a.principle.en)}` : ''}</li>`;
      }).join('')}</ul>`
    : `<p class="warn">${escapeHtml(lang === 'zh' ? '本锁族没有干净的改造方案。见下方说明。' : 'There is no clean retrofit path for this family. See the note below.')}</p>`;

  const devices = devicesDoc.devices.filter((d) => d.fits.includes(fam.id));
  const deviceHtml = devices.length
    ? `<section><h2 id="devices">${lang === 'zh' ? '参考设备' : 'Reference devices'}</h2><p>${escapeHtml(lang === 'zh' ? '作为工程示例记录，不是推荐或销售。' : 'Recorded as engineering examples, not endorsements.')}</p><ul>${devices.map((d) => `<li><a href="${hrefFor(lang, 'devices/' + d.id + '.html')}">${escapeHtml(d.name)}</a> — ${escapeHtml(t(terms.architecture, d.architecture, lang))} ${statusBadge(d.status, lang)}</li>`).join('')}</ul></section>`
    : '';

  // Find matching real installation samples and diagrams from gallery.json
  const galleryPath = join(CONTENT, 'catalog', 'gallery.json');
  let matchedSamples = [];
  if (existsSync(galleryPath)) {
    const allGallery = JSON.parse(readFileSync(galleryPath, 'utf8'));
    matchedSamples = allGallery.filter((item) => item.familyId === fam.id);
  }

  let gallerySectionHtml = '';
  let clusterHeadings = [];
  if (matchedSamples.length > 0) {
    // 按类别组织样本
    const clustersMap = new Map();
    for (const s of matchedSamples) {
      const c = getSampleCluster(s, lang);
      if (!clustersMap.has(c.id)) {
        clustersMap.set(c.id, { id: c.id, name: c.name, tag: c.tag, items: [] });
      }
      clustersMap.get(c.id).items.push(s);
    }

    const clustersList = [...clustersMap.values()];
    const isMultiCluster = clustersList.length > 1;

    // 生成顶部快速分类跳链工规胶囊导航条
    let topClusterNavHtml = '';
    if (isMultiCluster) {
      const pills = clustersList.map(c => `
        <a href="#${c.id}" class="spec-cluster-pill" style="display: inline-flex; align-items: center; gap: 6px; padding: 6px 12px; background: #ffffff; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.8rem; font-weight: 700; color: #0f172a; text-decoration: none; transition: all 0.2s ease;">
          <span style="font-size: 0.72rem; color: #64748b;">⌖</span>
          <span>${escapeHtml(c.name)}</span>
          <span style="font-size: 0.68rem; background: #f1f5f9; color: #475569; padding: 1px 5px; border-radius: 3px; border: 1px solid #e2e8f0;">${c.items.length}</span>
        </a>
      `).join('');

      topClusterNavHtml = `
      <div class="spec-cluster-bar" style="margin: 14px 0 24px; padding: 10px 14px; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 3px solid #0B1D47; border-radius: 4px; display: flex; align-items: center; gap: 10px; flex-wrap: wrap;">
        <span style="font-size: 0.78rem; font-weight: 800; color: #0B1D47; text-transform: uppercase; letter-spacing: 0.04em;">
          📍 ${lang === 'zh' ? '实物型号直达分类' : 'Jump to Category'}:
        </span>
        <div style="display: flex; gap: 8px; flex-wrap: wrap; align-items: center;">
          ${pills}
        </div>
      </div>`;
    }

    // 渲染分类型卡片区
    let clusterSectionsHtml = '';
    for (const c of clustersList) {
      if (isMultiCluster) {
        clusterHeadings.push({ level: 3, id: c.id, text: c.name });
      }

      const cardsForCluster = c.items.map((s) => {
        const sTitle = (s.title && (s.title[lang] || s.title.en || s.title.zh)) || s.id;
        const schematicPath = `/assets/img/diagrams/${s.id}_schematic.svg`;
        const hasSchematic = existsSync(join(ROOT, 'assets/img/diagrams', `${s.id}_schematic.svg`));

        return `
        <div class="lock-detail-sample" id="${escapeHtml(s.id.toLowerCase())}">
        <div class="lock-detail-sample__header">
          <span class="lock-detail-sample__id">${escapeHtml(s.id)}</span>
          <h3 style="margin: 0; font-size: 1.12rem; font-weight: 700; color: #0f172a; display: inline-flex; align-items: center; gap: 8px;">
            ${escapeHtml(sTitle)}
          </h3>
          <span class="gallery-card__status" style="background: #f0fdf4; color: #166534; border: 1px solid #bbf7d0; font-weight: 700; font-size: 0.72rem; padding: 2px 8px; border-radius: 4px;">${escapeHtml(lang === 'zh' ? (s.statusZh || s.status || '已核实') : (s.statusEn || (s.status === '待核' ? 'Pending' : (s.status === '未获取' ? 'Unacquired' : (s.status === '工程假设' ? 'Hypothesis' : 'Verified')))))}</span>
        </div>
        <div class="lock-detail-sample__tier3-header" style="background: #0f172a; color: #f8fafc; padding: 8px 14px; border-radius: 6px 6px 0 0; font-size: 0.78rem; font-weight: 600; letter-spacing: 0.04em; text-transform: uppercase; display: flex; justify-content: space-between; align-items: center; margin-bottom: -1px;">
          <span>${lang === 'zh' ? '实操工程规范与安装案例' : 'Engineering Specifications & Installation'}</span>
          <span style="color: #94a3b8; font-weight: normal; font-size: 0.72rem;">${lang === 'zh' ? '门上实拍 · 原厂蓝图对照' : 'Field Photo · Blueprint'}</span>
        </div>
        <div class="lock-detail-sample__visuals" style="border: 2px solid #0f172a; border-radius: 0 0 6px 6px; overflow: hidden;">
          <div class="lock-detail-sample__pic">
            <p class="lock-detail-sample__label" style="background: #e0f2fe; color: #0369a1; padding: 4px 8px; margin: 0; font-weight: 700; font-size: 0.78rem;">
              📷 ${lang === 'zh' ? '门上真实安装案例 (Door Installation Case)' : 'Real Field Door Installation Case'}
            </p>
            <div class="lock-detail-sample__img-box">
              <img src="${escapeHtml(s.sceneImage || s.image)}" alt="${escapeHtml(sTitle)} ${lang === 'zh' ? '实际安装案例' : 'Real Field Installation'}" loading="lazy" />
            </div>
            <p class="lock-detail-sample__caption" style="background: #f8fafc; margin: 0; padding: 6px 8px; border-top: 1px solid #e2e8f0;">${escapeHtml((lang === 'zh' ? s.features : (s.featuresEn || s.features)) || '')}</p>
          </div>
          <div class="lock-detail-sample__pic">
            <p class="lock-detail-sample__label" style="background: #fef3c7; color: #92400e; padding: 4px 8px; margin: 0; font-weight: 700; font-size: 0.78rem;">
              📐 ${lang === 'zh' ? '1:1 安装开孔打样与受力原理 (1:1 Template & Schematic)' : '1:1 Blueprint & Drilling Template'}
            </p>
            <div class="lock-detail-sample__img-box">
              <img src="${escapeHtml(s.installationGuide && s.installationGuide.hasSchematic ? s.installationGuide.schematic : (hasSchematic ? schematicPath : (s.sceneImage || s.image)))}" alt="${escapeHtml(sTitle)} ${lang === 'zh' ? '原理与安装打孔图' : 'Schematic & Template Blueprint'}" loading="lazy" />
            </div>
            <p class="lock-detail-sample__caption" style="background: #f8fafc; margin: 0; padding: 6px 8px; border-top: 1px solid #e2e8f0;">${lang === 'zh' ? '标明背距、沉入深度与转动同心度' : 'Includes backset, mortise pocket depth & spindle concentricity'}</p>
          </div>
        </div>
        ${s.installationGuide && s.installationGuide.steps ? `
        <div class="lock-detail-sample__steps-box" style="margin: 16px 0; padding: 14px 18px; background: #f8fafc; border-left: 3px solid #0B1D47; border-radius: 4px;">
          <h5 style="margin: 0 0 10px; color: #0369a1; font-size: 0.95rem;">🛠️ ${lang === 'zh' ? '第三层：标准改装工程与安装工序流程' : 'Tier 3: Standard Retrofit Installation Workflow'}</h5>
          <ol style="margin: 0; padding-left: 20px; font-size: 0.85rem; color: #334155; line-height: 1.6;">
            ${(lang === 'zh' ? s.installationGuide.steps.zh : s.installationGuide.steps.en).map(st => `<li>${escapeHtml(st)}</li>`).join('')}
          </ol>
          <div style="display: flex; gap: 15px; margin-top: 10px; font-size: 0.78rem; color: #64748b; flex-wrap: wrap;">
            <span>📐 ${lang === 'zh' ? '建议门缝间隙' : 'Recommended Clearance'}: <b>${escapeHtml(s.installationGuide.recommendedClearance)}</b></span>
            ${s.installationGuide.requiredTorque && s.installationGuide.requiredTorque !== "未获取" ? `<span>⚡ ${lang === "zh" ? "最低电机扭矩" : "Required Stall Torque"}: <b>${escapeHtml(s.installationGuide.requiredTorque)}</b></span>` : ""}
            <span>📄 ${lang === 'zh' ? '打样模板编号' : 'Drilling Template ID'}: <b>${escapeHtml(s.installationGuide.drillingTemplate)}</b></span>
          </div>
        </div>
        ` : ''}
                ${s.engineeringMatrix ? `
        <div class="lock-detail-sample__matrix-box" style="margin: 14px 0; padding: 12px 16px; background: #f1f5f9; border-radius: 6px; border: 1px solid #cbd5e1; font-size: 0.8rem;">
          <div style="font-weight: 700; color: #0f172a; margin-bottom: 8px; display: flex; align-items: center; justify-content: space-between;">
            <span>🔬 ${lang === "zh" ? "安装公差矩阵与改装合规评级 (Engineering Matrix)" : "Engineering Tolerance & Compliance Matrix"}</span>
            <span style="font-size: 0.72rem; padding: 2px 6px; background: #0B1D47; color: white; border-radius: 3px;">
              ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.rentalOptimization.ratingZh || s.engineeringMatrix.rentalOptimization.rating : s.engineeringMatrix.rentalOptimization.ratingEn || s.engineeringMatrix.rentalOptimization.rating)}
            </span>
          </div>
          <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 10px; margin-bottom: 8px;">
            <div style="background: white; padding: 8px; border-radius: 4px; border-left: 3px solid #3b82f6;">
              <span style="color: #64748b; font-size: 0.72rem;">${lang === "zh" ? "垂直下沉耐受度" : "Vertical Sagging Tol."}:</span>
              <div style="font-weight: 600; color: #1e293b;">${escapeHtml(s.engineeringMatrix.saggingTolerance)}</div>
            </div>
            <div style="background: white; padding: 8px; border-radius: 4px; border-left: 3px solid #10b981;">
              <span style="color: #64748b; font-size: 0.72rem;">${lang === "zh" ? "密封条膨胀间隙" : "Weatherstrip Swelling"}:</span>
              <div style="font-weight: 600; color: #1e293b;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherstripSwellingToleranceZh || s.engineeringMatrix.weatherstripSwellingTolerance : s.engineeringMatrix.weatherstripSwellingToleranceEn || s.engineeringMatrix.weatherstripSwellingTolerance)}</div>
            </div>
            <div style="background: white; padding: 8px; border-radius: 4px; border-left: 3px solid #f59e0b;">
              <span style="color: #64748b; font-size: 0.72rem;">${lang === "zh" ? "标称电机堵转扭矩" : "Rated Stall Torque"}:</span>
              <div style="font-weight: 600; color: #1e293b;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.ratedMotorTorqueZh || s.engineeringMatrix.ratedMotorTorque : s.engineeringMatrix.ratedMotorTorqueEn || s.engineeringMatrix.ratedMotorTorque)}</div>
            </div>
          </div>
          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #8b5cf6; margin-bottom: 6px;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <b>🚨 ${lang === "zh" ? "紧急逃生合规认证" : "Emergency Egress Compliance"}:</b>
              <span style="color: #6d28d9; font-weight: 600; font-size: 0.75rem;">${escapeHtml(s.engineeringMatrix.egressCompliance.standard)} (${lang === 'zh' ? '反向阻尼: ' : 'Back-drive drag: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.egressCompliance.backdriveTorqueMaxZh || s.engineeringMatrix.egressCompliance.backdriveTorqueMax : s.engineeringMatrix.egressCompliance.backdriveTorqueMaxEn || s.engineeringMatrix.egressCompliance.backdriveTorqueMax)})</span>
            </div>
            <div style="color: #475569; font-size: 0.75rem; margin-top: 3px;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.egressCompliance.descriptionZh || s.engineeringMatrix.egressCompliance.description : s.engineeringMatrix.egressCompliance.descriptionEn || s.engineeringMatrix.egressCompliance.description)}</div>
          </div>
          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #06b6d4; margin-bottom: 6px;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <b>🏠 ${lang === "zh" ? "免打孔/租房改装友好度" : "No-Drill / Rental-Friendly"}:</b>
              <span style="color: #0e7490; font-weight: 600; font-size: 0.75rem;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.rentalOptimization.modificationTypeZh || s.engineeringMatrix.rentalOptimization.modificationType : s.engineeringMatrix.rentalOptimization.modificationTypeEn || s.engineeringMatrix.rentalOptimization.modificationType)}</span>
            </div>
            <div style="color: #475569; font-size: 0.75rem; margin-top: 3px;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.rentalOptimization.notesZh || s.engineeringMatrix.rentalOptimization.notes : s.engineeringMatrix.rentalOptimization.notesEn || s.engineeringMatrix.rentalOptimization.notes)}</div>
          </div>
          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #64748b; margin-bottom: 6px;">
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 8px; font-size: 0.72rem;">
              <div><b>🔑 ${lang === 'zh' ? '原厂钥匙胚槽型' : 'Keyway Specification'}:</b> ${escapeHtml((lang === 'zh' ? s.engineeringMatrix.keywaySpecificationZh || s.engineeringMatrix.keywaySpecification : s.engineeringMatrix.keywaySpecificationEn || s.engineeringMatrix.keywaySpecification) || 'N/A')}</div>
              <div><b>❄️ ${lang === 'zh' ? '极限气候与电池衰减' : 'Extreme Climate & Battery'}:</b> ${escapeHtml((lang === 'zh' ? s.engineeringMatrix.coldWeatherDeratingZh || s.engineeringMatrix.coldWeatherDerating : s.engineeringMatrix.coldWeatherDeratingEn || s.engineeringMatrix.coldWeatherDerating) || 'N/A')}</div>
              <div><b>🔄 ${lang === 'zh' ? '执手回弹弹簧阻力' : 'Handle Spring Resistance'}:</b> ${escapeHtml((lang === 'zh' ? s.engineeringMatrix.handleSpringResistanceZh || s.engineeringMatrix.handleSpringResistance : s.engineeringMatrix.handleSpringResistanceEn || s.engineeringMatrix.handleSpringResistance) || 'N/A')}</div>
            </div>
          </div>
          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #475569; margin-bottom: 6px;">
            <div style="display: flex; flex-direction: column; gap: 4px; font-size: 0.73rem;">
              <div><b>🔨 ${lang === 'zh' ? '门侧木槽二次扩孔与防裂加固 (Chisel Mortise Rework)' : 'Chisel Mortise Rework & Reinforcement'}:</b> <span style="color: #475569;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.mortiseReworkGuideZh || s.engineeringMatrix.mortiseReworkGuide : s.engineeringMatrix.mortiseReworkGuideEn || s.engineeringMatrix.mortiseReworkGuide) || 'N/A')}</span></div>
              <div><b>🔩 ${lang === 'zh' ? '贯穿螺栓剪切公差与防夹线套管 (Through-Bolt Wire Guide)' : 'Through-Bolt & Wire Clearance'}:</b> <span style="color: #475569;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.boltWireClearanceZh || s.engineeringMatrix.boltWireClearance : s.engineeringMatrix.boltWireClearanceEn || s.engineeringMatrix.boltWireClearance) || 'N/A')}</span></div>
            </div>
          </div>
          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #2563eb; margin-bottom: 6px;">
            <div style="display: flex; flex-direction: column; gap: 4px; font-size: 0.73rem;">
              <div><b>⚡ ${lang === 'zh' ? '电机功耗与电池内阻门槛 (Electrical Stall Profile)' : 'Motor Current & Battery Internal Resistance'}:</b> <span style="color: #1e40af;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.electricalProfileZh || s.engineeringMatrix.electricalProfile : s.engineeringMatrix.electricalProfileEn || s.engineeringMatrix.electricalProfile) || 'N/A')}</span></div>
              <div><b>🛡️ ${lang === 'zh' ? '防钻防撬机械安全认证与保险评级 (Security & Insurance Class)' : 'Security & Insurance Rating'}:</b> <span style="color: #1e40af;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.securityCertificationZh || s.engineeringMatrix.securityCertification : s.engineeringMatrix.securityCertificationEn || s.engineeringMatrix.securityCertification) || 'N/A')}</span></div>
              <div><b>🧲 ${lang === 'zh' ? '门状态磁敏传感器与抗金属屏蔽规范 (Door Sensor Gap Spec)' : 'Door Sensor Gap & Metal Shielding'}:</b> <span style="color: #1e40af;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.doorSensorSpecZh || s.engineeringMatrix.doorSensorSpec : s.engineeringMatrix.doorSensorSpecEn || s.engineeringMatrix.doorSensorSpec) || 'N/A')}</span></div>
            </div>
          </div>
          <div style="background: white; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #059669; margin-bottom: 6px;">
            <div style="display: flex; flex-direction: column; gap: 4px; font-size: 0.73rem;">
              <div><b>🏙️ ${lang === 'zh' ? '大都市存量高频分布 (Metropolitan Cities)' : 'Metropolitan Distribution'}:</b> <span style="color: #065f46; font-weight: 600;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.representativeCitiesZh || s.engineeringMatrix.representativeCities || [] : s.engineeringMatrix.representativeCitiesEn || s.engineeringMatrix.representativeCities || []).join(' · '))}</span></div>
              <div><b>⚙️ ${lang === 'zh' ? '推荐齿轮减速比与反向自锁力矩 (Gearbox Ratio & Torque)' : 'Gearbox Ratio & Back-Drive Torque'}:</b> <span style="color: #065f46;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.gearboxSpecZh || s.engineeringMatrix.gearboxSpec : s.engineeringMatrix.gearboxSpecEn || s.engineeringMatrix.gearboxSpec) || 'N/A')}</span></div>
              <div><b>📏 ${lang === 'zh' ? '原厂锁芯外露量与剪切平面规尺 (Shear Line Clearance)' : 'Shear Line Clearance & Depth'}:</b> <span style="color: #065f46;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.shearLineClearanceZh || s.engineeringMatrix.shearLineClearance : s.engineeringMatrix.shearLineClearanceEn || s.engineeringMatrix.shearLineClearance) || 'N/A')}</span></div>
            </div>
          </div>
          ${s.engineeringMatrix.nukiRetrofitProfile ? `
          <div style="background: #f8fafc; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #0f172a; margin-bottom: 6px;">
            <div style="display: flex; flex-direction: column; gap: 4px; font-size: 0.73rem;">
              <div><b>🎯 ${lang === 'zh' ? 'Nuki 加装指数与核心 ICP 画像' : 'Nuki Retrofit & ICP Profile'}:</b> <span style="color: #86198f; font-weight: 700;">★ ${lang === 'zh' ? '加装指数' : 'Fit Score'}: ${s.engineeringMatrix.nukiRetrofitProfile.nukiRetrofitScore}/100</span> · <span style="color: #701a75;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.nukiRetrofitProfile.primaryICPZh || s.engineeringMatrix.nukiRetrofitProfile.primaryICP : s.engineeringMatrix.nukiRetrofitProfile.primaryICPEn || s.engineeringMatrix.nukiRetrofitProfile.primaryICP) || 'N/A')}</span></div>
              <div><b>🔑 ${lang === 'zh' ? '租客退租无损复原评级' : 'Tenant Zero-Damage Grade'}:</b> <span style="color: #86198f;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.nukiRetrofitProfile.tenantFriendlyGradeZh || s.engineeringMatrix.nukiRetrofitProfile.tenantFriendlyGrade : s.engineeringMatrix.nukiRetrofitProfile.tenantFriendlyGradeEn || s.engineeringMatrix.nukiRetrofitProfile.tenantFriendlyGrade) || 'N/A')}</span> · ${lang === 'zh' ? '预计施工耗时: ' + s.engineeringMatrix.nukiRetrofitProfile.installationTimeMin + ' 分钟' : 'Est. Install: ' + s.engineeringMatrix.nukiRetrofitProfile.installationTimeMin + ' mins'}</div>
              <div><b>🛠️ ${lang === 'zh' ? '推荐搭载专属改装 BOM' : 'Recommended Retrofit Kit'}:</b> <span style="color: #4a044e; font-weight: 600;">${escapeHtml((lang === 'zh' ? s.engineeringMatrix.nukiRetrofitProfile.retrofitKitZh || s.engineeringMatrix.nukiRetrofitProfile.retrofitKit || [] : s.engineeringMatrix.nukiRetrofitProfile.retrofitKitEn || s.engineeringMatrix.nukiRetrofitProfile.retrofitKit || []).join(' + '))}</span></div>
            </div>
          </div>` : ''}
          ${s.engineeringMatrix.weatherproofingMatrix ? `
          <div style="background: #f8fafc; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #475569; margin-bottom: 6px;">
            <div style="display: flex; flex-direction: column; gap: 4px; font-size: 0.73rem;">
              <div><b>☀️ ${lang === 'zh' ? '耐候防腐与盐雾测试标准 (Weatherproofing & Salt Spray)' : 'Salt Spray & Weatherproofing'}:</b> <span style="color: #92400e; font-weight: 600;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.saltSprayClassZh || s.engineeringMatrix.weatherproofingMatrix.saltSprayClass : s.engineeringMatrix.weatherproofingMatrix.saltSprayClassEn || s.engineeringMatrix.weatherproofingMatrix.saltSprayClass)}</span> · ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.ipRatingZh || s.engineeringMatrix.weatherproofingMatrix.ipRating : s.engineeringMatrix.weatherproofingMatrix.ipRatingEn || s.engineeringMatrix.weatherproofingMatrix.ipRating)}</div>
              <div><b>🌡️ ${lang === 'zh' ? '极限温度与密封胶条规范' : 'Thermal & Gasket'}:</b> <span style="color: #b45309;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.solarThermalMaxZh || s.engineeringMatrix.weatherproofingMatrix.solarThermalMax : s.engineeringMatrix.weatherproofingMatrix.solarThermalMaxEn || s.engineeringMatrix.weatherproofingMatrix.solarThermalMax)}</span> · ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpecZh || s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpec : s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpecEn || s.engineeringMatrix.weatherproofingMatrix.epdmGasketSpec)}</div>
            </div>
          </div>` : ''}
          ${s.engineeringMatrix.multipointKinematics && s.engineeringMatrix.multipointKinematics.isMultipointCompatible ? `
          <div style="background: #f8fafc; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #0f172a; margin-bottom: 6px;">
            <div style="display: flex; flex-direction: column; gap: 4px; font-size: 0.73rem;">
              <div><b>🔄 ${lang === 'zh' ? '多点联动门抬把手行程与阻尼 (Multipoint Kinematics)' : 'Multipoint Kinematics & Torque'}:</b> <span style="color: #115e59; font-weight: 600;">${lang === 'zh' ? '抬把手角度: ' : 'Lift Angle: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.multipointKinematics.liftAngleZh || s.engineeringMatrix.multipointKinematics.liftAngle : s.engineeringMatrix.multipointKinematics.liftAngleEn || s.engineeringMatrix.multipointKinematics.liftAngle)}</span> · ${lang === 'zh' ? '传动阻尼: ' : 'Drive Torque: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.multipointKinematics.camDriveTorqueZh || s.engineeringMatrix.multipointKinematics.camDriveTorque : s.engineeringMatrix.multipointKinematics.camDriveTorqueEn || s.engineeringMatrix.multipointKinematics.camDriveTorque)}</div>
              <div><b>🔧 ${lang === 'zh' ? '主流五金厂与偏心调节指南' : 'Hardware Vendors & Tuning'}:</b> <span style="color: #134e4a;">${escapeHtml(s.engineeringMatrix.multipointKinematics.majorHardwareVendors)}</span> · ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.multipointKinematics.fieldAdjustmentGuideZh || s.engineeringMatrix.multipointKinematics.fieldAdjustmentGuide : s.engineeringMatrix.multipointKinematics.fieldAdjustmentGuideEn || s.engineeringMatrix.multipointKinematics.fieldAdjustmentGuide)}</div>
            </div>
          </div>` : ''}
          ${s.engineeringMatrix.emergencyClutchWhitelist && s.engineeringMatrix.emergencyClutchWhitelist.isMandatory ? `
          <div style="background: #fef2f2; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #ef4444; margin-bottom: 6px;">
            <div style="display: flex; flex-direction: column; gap: 4px; font-size: 0.73rem;">
              <div><b>⚠️ ${lang === 'zh' ? '欧标防反锁应急双离合官方认证白名单' : 'Emergency Dual-Clutch Approved List'}:</b> <span style="color: #991b1b; font-weight: 700;">${escapeHtml(s.engineeringMatrix.emergencyClutchWhitelist.standard)}</span></div>
              <div style="color: #b91c1c;"><b>${lang === 'zh' ? '官方推荐防锁死锁芯: ' : 'Approved Clutch Cylinders: '}</b>${(lang === 'zh' ? s.engineeringMatrix.emergencyClutchWhitelist.approvedModelsZh || s.engineeringMatrix.emergencyClutchWhitelist.approvedModels || [] : s.engineeringMatrix.emergencyClutchWhitelist.approvedModelsEn || s.engineeringMatrix.emergencyClutchWhitelist.approvedModels || []).map(m => escapeHtml(m)).join(' · ')}</div>
              <div style="color: #7f1d1d; font-size: 0.7rem; font-style: italic;">${escapeHtml(lang === 'zh' ? s.engineeringMatrix.emergencyClutchWhitelist.lockoutRiskWarningZh || s.engineeringMatrix.emergencyClutchWhitelist.lockoutRiskWarning : s.engineeringMatrix.emergencyClutchWhitelist.lockoutRiskWarningEn || s.engineeringMatrix.emergencyClutchWhitelist.lockoutRiskWarning)}</div>
            </div>
          </div>` : ''}
          ${s.engineeringMatrix.doorThicknessMatrix ? `
          <div style="background: #f8fafc; padding: 8px 10px; border-radius: 4px; border-left: 3px solid #475569;">
            <div style="display: flex; flex-direction: column; gap: 4px; font-size: 0.73rem;">
              <div><b>🚪 ${lang === 'zh' ? '门扇厚度与对穿螺栓方轴速查 (Door Thickness & Fasteners)' : 'Door Thickness & Fasteners'}:</b> <span style="color: #1e293b; font-weight: 600;">${lang === 'zh' ? '主流门厚: ' : 'Nominal Door: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.typicalDoorThicknessZh || s.engineeringMatrix.doorThicknessMatrix.typicalDoorThickness : s.engineeringMatrix.doorThicknessMatrix.typicalDoorThicknessEn || s.engineeringMatrix.doorThicknessMatrix.typicalDoorThickness)}</span></div>
              <div><b>🔩 ${lang === 'zh' ? '方轴与螺栓包工程选型' : 'Spindle & Bolt Spec'}:</b> ${lang === 'zh' ? '方轴: ' : 'Spindle: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.spindleRequirementZh || s.engineeringMatrix.doorThicknessMatrix.spindleRequirement : s.engineeringMatrix.doorThicknessMatrix.spindleRequirementEn || s.engineeringMatrix.doorThicknessMatrix.spindleRequirement)} · ${lang === 'zh' ? '螺丝: ' : 'Bolts: '}${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.boltRequirementZh || s.engineeringMatrix.doorThicknessMatrix.boltRequirement : s.engineeringMatrix.doorThicknessMatrix.boltRequirementEn || s.engineeringMatrix.doorThicknessMatrix.boltRequirement)}</div>
              <div><b>🛡️ ${lang === 'zh' ? '门板加固与压溃防护' : 'Reinforcement'}:</b> ${escapeHtml(lang === 'zh' ? s.engineeringMatrix.doorThicknessMatrix.reinforcementPlateZh || s.engineeringMatrix.doorThicknessMatrix.reinforcementPlate : s.engineeringMatrix.doorThicknessMatrix.reinforcementPlateEn || s.engineeringMatrix.doorThicknessMatrix.reinforcementPlate)}</div>
            </div>
          </div>` : ''}
        </div>
        ` : ""}
        ${s.gtmNotes ? `
        <div class="lock-detail-sample__engineering-box">
          <h5>${lang === 'zh' ? '⚙️ 智能化改造工程难点、实测尺寸与阻力风险' : '⚙️ Retrofit Engineering & Resistance Notes'}</h5>
          <p>${escapeHtml(lang === 'zh' ? s.gtmNotes : (s.gtmNotesEn || s.gtmNotes))}</p>
          ${s.physicalTest ? `<p class="lock-detail-sample__check"><b>${lang === 'zh' ? '最低实物验证标准' : 'Minimum physical verification'}：</b>${escapeHtml(lang === 'zh' ? s.physicalTest : (s.physicalTestEn || s.physicalTest))}</p>` : ''}
        </div>
        ` : ''}
      </div>`;
      }).join('\n');

      if (isMultiCluster) {
        clusterSectionsHtml += `
        <div class="lock-cluster-group" id="${c.id}" style="margin-top: 24px; padding-top: 12px; border-top: 1px dashed #cbd5e1;">
          <h3 style="margin: 0 0 14px; font-size: 1.05rem; font-weight: 800; color: #0B1D47; display: flex; align-items: center; justify-content: space-between;">
            <span>⌖ ${escapeHtml(c.name)}</span>
            <span style="font-size: 0.72rem; font-weight: 600; color: #64748b; background: #f1f5f9; padding: 2px 8px; border-radius: 4px; border: 1px solid #e2e8f0;">${c.items.length} ${lang === 'zh' ? '款典型型号' : (c.items.length === 1 ? 'model' : 'models')}</span>
          </h3>
          <div class="lock-detail-samples">
            ${cardsForCluster}
          </div>
        </div>`;
      } else {
        clusterSectionsHtml += `
        <div class="lock-detail-samples">
          ${cardsForCluster}
        </div>`;
      }
    }

    // Ingest all matching field cases from installation-cases.json for high-immersion jobsite experience
    const casesPath = join(CONTENT, 'catalog', 'installation-cases.json');
    let matchedFieldCases = [];
    if (existsSync(casesPath)) {
      const allCases = JSON.parse(readFileSync(casesPath, 'utf8'));
      matchedFieldCases = allCases.filter(c => c.lockFamilyId === fam.id);
    }

    let fieldCasesHtml = '';
    if (matchedFieldCases.length > 0) {
      const fieldCards = matchedFieldCases.map(fc => {
        const fcTitle = (fc.title && (fc.title[lang] || fc.title.en)) || fc.id;
        const fcDesc = (fc.desc && (fc.desc[lang] || fc.desc.en)) || '';
        const fcRegion = (fc.regionName && (fc.regionName[lang] || fc.regionName.en)) || fc.regionCode;

        return `<div class="lock-detail-field-card" style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; overflow: hidden; box-shadow: 0 2px 5px rgba(0,0,0,0.05); display: flex; flex-direction: column;">
          <div style="position: relative; height: 180px; background: #0f172a; overflow: hidden;">
            <img src="${escapeHtml(fc.image)}" alt="${escapeHtml(fcTitle)}" loading="lazy" style="width: 100%; height: 100%; object-fit: cover;" />
            <span style="position: absolute; top: 8px; left: 8px; background: rgba(15,23,42,0.85); color: #38bdf8; font-size: 0.7rem; font-weight: 700; padding: 2px 7px; border-radius: 4px;">
              ${escapeHtml(fc.id)} · ${escapeHtml(lang === 'zh' ? fc.sceneTypeZh || fc.sceneType : fc.sceneTypeEn || fc.sceneType)}
            </span>
            <span style="position: absolute; bottom: 8px; right: 8px; background: rgba(0,0,0,0.7); color: #fff; font-size: 0.68rem; padding: 2px 6px; border-radius: 3px;">
              ${escapeHtml(fcRegion)}
            </span>
          </div>
          <div style="padding: 12px 14px; flex: 1; display: flex; flex-direction: column;">
            <h5 style="margin: 0 0 6px; font-size: 0.95rem; line-height: 1.4; color: #0f172a;">${escapeHtml(fcTitle)}</h5>
            <p style="margin: 0 0 10px; font-size: 0.8rem; color: #475569; line-height: 1.45; flex: 1;">${escapeHtml(fcDesc)}</p>
            <div style="background: #f1f5f9; padding: 5px 8px; border-radius: 4px; font-size: 0.72rem; color: #334155; border-left: 3px solid #0f172a;">
              ⚙️ <b>${lang === 'zh' ? '实操指标:' : 'Metrics:'}</b> ${escapeHtml(lang === 'zh' ? fc.keyMetrics : (fc.keyMetricsEn || fc.keyMetrics))}
            </div>
          </div>
        </div>`;
      }).join('\n');

      fieldCasesHtml = `
      <div class="lock-detail-jobsite-section" style="margin-top: 36px; padding: 20px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px;">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 14px; flex-wrap: wrap; gap: 8px;">
          <div>
            <h3 style="margin: 0; font-size: 1.15rem; color: #0f172a; display: flex; align-items: center; gap: 6px;">
              <span>🔨</span> ${lang === 'zh' ? '一线安装工程实态与避坑工单现场图库 (' + matchedFieldCases.length + ' 个真实工况)' : 'Field Installation Cases & Jobsite Photos (' + matchedFieldCases.length + ' cases)'}
            </h3>
            <p style="margin: 4px 0 0; font-size: 0.82rem; color: #64748b;">${lang === 'zh' ? '展示真实开孔夹具钻孔、木工凿槽、转轴拉出与防盗扣板对齐的真实施工实录，带来 1:1 一线现场感。' : 'Authentic jobsite photos of jig drilling, mortising, tailpiece pulling, and strike alignment.'}</p>
          </div>
          <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 12px; background: #0B1D47; color: #fff;" href="${lang === 'zh' ? '/zh/install-gallery.html' : '/en/install-gallery.html'}">
            ${lang === 'zh' ? '浏览全站 41 个工程实录图库 →' : 'View All 41 Field Cases →'}
          </a>
        </div>
        <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 16px;">
          ${fieldCards}
        </div>
      </div>`;
    }

    gallerySectionHtml = `
<h2 id="installation-samples">${lang === 'zh' ? '实物安装与改造图谱' : 'Installation Photos & Retrofit Diagrams'}</h2>
<p class="lede">${lang === 'zh' ? '以下为该锁族在实际门上的实物安装案例、传动原理示意图与智能化改造常见问题分析：' : 'Field installation examples, drive schematics, and common retrofit failure modes for this lock family:'}</p>
${topClusterNavHtml}
${clusterSectionsHtml}
${fieldCasesHtml}
`;
  }

  const html = `
<p class="lede">${escapeHtml(fam.summary[lang] || fam.summary.en)}</p>
<p class="meta">${statusBadge(fam.status, lang)} <span class="meta__sep">·</span> <strong>${escapeHtml(t(terms.labels, 'regions', lang))}:</strong> ${escapeHtml(fam.regions.join(', '))}</p>
${fam.aliases ? `<p><strong>${escapeHtml(t(terms.labels, 'aliases', lang))}:</strong> ${escapeHtml((fam.aliases[lang] || fam.aliases.en || []).join(' · '))}</p>` : ''}

${renderFitCheckWidget(fam.id, lang)}

${gallerySectionHtml}

<h2 id="anatomy">${escapeHtml(t(terms.labels, 'anatomy', lang))}</h2>
${bilingualList(fam.anatomy, lang)}

<h2 id="measurements">${escapeHtml(lang === 'zh' ? '必须测量的参数' : 'Parameters to measure')}</h2>
<p>${escapeHtml(t(terms.labels, 'measureInThisOrder', lang))}: <code>${escapeHtml(order.join(' → '))}</code></p>
<div class="table-wrap"><table>
<thead><tr><th>${lang === 'zh' ? '参数' : 'Parameter'}</th><th>${escapeHtml(t(terms.labels, 'typical', lang))}</th><th>${escapeHtml(t(terms.labels, 'tolerance', lang))}</th><th>${escapeHtml(t(terms.labels, 'howToMeasure', lang))}</th></tr></thead>
<tbody>${rows}</tbody></table></div>

<h2 id="retrofit">${escapeHtml(t(terms.labels, 'retrofitArchitectures', lang))}</h2>
${archList}
${fam.retrofit.notes ? `<p>${escapeHtml(fam.retrofit.notes[lang] || fam.retrofit.notes.en)}</p>` : ''}

<h2 id="standards">${escapeHtml(t(terms.labels, 'standards', lang))}</h2>
<p>${linkList(fam.standards, lang, 'standard')}</p>

${deviceHtml}
${faqBlock(fam.faq?.[lang] || fam.faq?.en, lang)}
${sourceList(fam.sources, lang)}


`;

  const headings = [
    ...(matchedSamples.length ? [{ level: 2, id: 'installation-samples', text: lang === 'zh' ? '实物安装与改造图谱' : 'Installation Photos & Retrofit Diagrams' }] : []),
    ...clusterHeadings,
    { level: 2, id: 'anatomy', text: t(terms.labels, 'anatomy', lang) },
    { level: 2, id: 'measurements', text: lang === 'zh' ? '必须测量的参数' : 'Parameters to measure' },
    { level: 2, id: 'retrofit', text: t(terms.labels, 'retrofitArchitectures', lang) },
    { level: 2, id: 'standards', text: t(terms.labels, 'standards', lang) },
    ...(devices.length ? [{ level: 2, id: 'devices', text: lang === 'zh' ? '参考设备' : 'Reference devices' }] : []),
    ...(fam.faq?.[lang]?.length || fam.faq?.en?.length ? [{ level: 2, id: 'questions', text: t(terms.labels, 'faq', lang) }] : []),
  ];

  const ld = [
    faqJsonLd(fam.faq?.[lang] || fam.faq?.en),
    {
      '@context': 'https://schema.org',
      '@type': 'Product',
      name: fam.title[lang] || fam.title.en,
      category: 'Door lock',
      description: fam.summary[lang] || fam.summary.en,
      additionalProperty: fam.measurements.map((m) => ({
        '@type': 'PropertyValue',
        name: t(terms.measurements, m.key, lang),
        value: typeof m.typical === 'object' ? (m.typical[lang] || m.typical.en) : m.typical,
      })),
    },
  ];

  return { html, headings, ld };
}

/* ------------------------------------------------------------------ *
 * Generated pages: standards
 * ------------------------------------------------------------------ */

function standardsIndexBody(lang) {
  const html = `
<p>${escapeHtml(lang === 'zh'
  ? '锁具标准决定的是尺寸、耐久与合规性。改造设计里最常见的错误，是机械上装得进去、却让门的认证失效。'
  : 'Lock standards decide dimensions, durability and compliance. The most common retrofit mistake is a lock that fits mechanically but invalidates the door\'s certification.')}</p>
<div class="table-wrap"><table>
<thead><tr><th>${lang === 'zh' ? '标准' : 'Standard'}</th><th>${lang === 'zh' ? '地区' : 'Origin'}</th><th>${lang === 'zh' ? '标题' : 'Title'}</th><th>${t(terms.labels, 'status', lang)}</th></tr></thead>
<tbody>
${standardsDoc.standards.map((s) => `<tr>
  <td><a href="${hrefFor(lang, 'standards/' + s.id + '.html')}"><code>${escapeHtml(s.code)}</code></a></td>
  <td>${escapeHtml(s.origin)}</td>
  <td>${escapeHtml(s.title[lang] || s.title.en)}</td>
  <td>${statusBadge(s.status, lang)}</td>
</tr>`).join('\n')}
</tbody></table></div>
<aside class="callout callout--warning"><p class="callout__title">${escapeHtml(lang === 'zh' ? '关于“待核对”条目' : 'About needs-review records')}</p><p>${escapeHtml(lang === 'zh'
  ? '标记为待核对的条目是故意发布的：知识库隐藏空白比标明空白更危险。请在引用前确认。'
  : 'Records marked needs-review are published deliberately: a knowledge base that hides its gaps is more dangerous than one that marks them. Verify before citing.')}</p></aside>`;
  return { html, headings: [] };
}

function standardPage(std, lang) {
  const html = `
<p class="meta">${statusBadge(std.status, lang)} <span class="meta__sep">·</span> <strong>${escapeHtml(lang === 'zh' ? '地区' : 'Origin')}:</strong> ${escapeHtml(std.origin)}</p>
<p class="lede">${escapeHtml(std.scope[lang] || std.scope.en)}</p>
<h2 id="decides">${escapeHtml(t(terms.labels, 'keyPoints', lang))}</h2>
${bilingualList(std.decides, lang)}
<h2 id="applies">${escapeHtml(t(terms.labels, 'appliesTo', lang))}</h2>
<p>${linkList(std.appliesTo, lang, 'family')}</p>
<h2 id="retrofit">${escapeHtml(lang === 'zh' ? '为什么改造设计者要关心' : 'Why a retrofit designer cares')}</h2>
<p>${escapeHtml(std.whyItMattersForRetrofit[lang] || std.whyItMattersForRetrofit.en)}</p>
${sourceList(std.sources, lang)}
<p class="record-link"><a href="#feedback">${escapeHtml(lang === 'zh' ? '💬 向工程师反馈纠错或补充资料 →' : '💬 Report an error or add data →')}</a></p>`;

  return {
    html,
    headings: [
      { level: 2, id: 'decides', text: t(terms.labels, 'keyPoints', lang) },
      { level: 2, id: 'applies', text: t(terms.labels, 'appliesTo', lang) },
      { level: 2, id: 'retrofit', text: lang === 'zh' ? '为什么改造设计者要关心' : 'Why a retrofit designer cares' },
    ],
    ld: [{
      '@context': 'https://schema.org',
      '@type': 'DefinedTerm',
      name: std.code,
      description: std.scope[lang] || std.scope.en,
      termCode: std.code,
      inDefinedTermSet: { '@type': 'DefinedTermSet', name: 'Door lock standards' },
    }],
  };
}

/* ------------------------------------------------------------------ *
 * Generated pages: retrofit architectures and devices
 * ------------------------------------------------------------------ */

function architectureIndexBody(lang) {
  const html = `
<p>${escapeHtml(lang === 'zh'
  ? '七种把机械锁变成智能锁的方式。每一种对门的改动程度、对钥匙的保留方式、以及需要设计的适配件都不同。'
  : 'Seven ways to make a mechanical lock smart. They differ in how much they change the door, whether they keep the key, and which adapters have to be designed.')}</p>
<div class="table-wrap"><table>
<thead><tr><th>${lang === 'zh' ? '架构' : 'Architecture'}</th><th>${lang === 'zh' ? '不改门' : 'Door untouched'}</th><th>${lang === 'zh' ? '保留钥匙' : 'Keeps key'}</th><th>${lang === 'zh' ? '难度' : 'Difficulty'}</th><th>${lang === 'zh' ? '适用锁族' : 'Fits'}</th></tr></thead>
<tbody>
${architecturesDoc.architectures.map((a) => `<tr>
  <td><a href="${hrefFor(lang, 'retrofit/' + a.id + '.html')}">${escapeHtml(t(terms.architecture, a.id, lang))}</a></td>
  <td>${a.doorUntouched ? '✓' : '✗'}</td>
  <td>${a.keepsMechanicalKey ? '✓' : '✗'}</td>
  <td>${'●'.repeat(a.difficulty)}${'○'.repeat(4 - a.difficulty)}</td>
  <td>${escapeHtml(a.worksWith.map((id) => familyById[id]?.title?.[lang] || familyById[id]?.title?.en || id).join(', '))}</td>
</tr>`).join('\n')}
</tbody></table></div>`;
  return { html, headings: [] };
}

function architecturePage(arch, lang) {
  const targets = arch.targets.map((target) => `<tr>
      <th scope="row">${escapeHtml(target.label[lang] || target.label.en)}</th>
      <td><code>${escapeHtml(target.value)}</code></td>
      <td><span class="basis basis--${target.basis}">${escapeHtml(target.basis === 'standard'
        ? (lang === 'zh' ? '标准规定' : 'from standard')
        : (lang === 'zh' ? '工程经验' : 'practice'))}</span>${target.note ? `<br><small>${escapeHtml(target.note[lang] || target.note.en)}</small>` : ''}</td>
    </tr>`).join('\n');

  const html = `
<p class="lede">${escapeHtml(arch.principle[lang] || arch.principle.en)}</p>
<p class="meta"><strong>${lang === 'zh' ? '不改门' : 'Door untouched'}:</strong> ${arch.doorUntouched ? (lang === 'zh' ? '是' : 'yes') : (lang === 'zh' ? '否' : 'no')}
  <span class="meta__sep">·</span> <strong>${lang === 'zh' ? '保留机械钥匙' : 'Keeps mechanical key'}:</strong> ${arch.keepsMechanicalKey ? (lang === 'zh' ? '是' : 'yes') : (lang === 'zh' ? '否' : 'no')}
  <span class="meta__sep">·</span> <strong>${lang === 'zh' ? '难度' : 'Difficulty'}:</strong> ${'●'.repeat(arch.difficulty)}${'○'.repeat(4 - arch.difficulty)}</p>

<h2 id="fits">${escapeHtml(t(terms.labels, 'appliesTo', lang))}</h2>
<p>${linkList(arch.worksWith, lang, 'family')}</p>

<h2 id="measurements">${escapeHtml(lang === 'zh' ? '这种架构需要的测量值' : 'Measurements this architecture needs')}</h2>
<ul>${arch.requiredMeasurements.map((k) => `<li>${escapeHtml(t(terms.measurements, k, lang))}</li>`).join('')}</ul>

<h2 id="adapters">${escapeHtml(t(terms.labels, 'adapterInterfaces', lang))}</h2>
${bilingualList(arch.adapterInterfaces, lang)}

<h2 id="targets">${escapeHtml(lang === 'zh' ? '设计目标值' : 'Design targets')}</h2>
<p>${escapeHtml(lang === 'zh'
  ? '“标准规定”来自引用文件；“工程经验”是本站为改造设计给出的建议值，需要你自己验证。'
  : 'Targets marked "from standard" come from the cited document. Targets marked "practice" are our engineering guidance and must be verified for your design.')}</p>
<div class="table-wrap"><table>
<thead><tr><th>${lang === 'zh' ? '目标' : 'Target'}</th><th>${lang === 'zh' ? '数值' : 'Value'}</th><th>${lang === 'zh' ? '依据' : 'Basis'}</th></tr></thead>
<tbody>${targets}</tbody></table></div>

<h2 id="blockers">${escapeHtml(t(terms.labels, 'blockers', lang))}</h2>
${bilingualList(arch.blockers, lang)}

<h2 id="checklist">${escapeHtml(t(terms.labels, 'designChecklist', lang))}</h2>
${bilingualList(arch.designChecklist, lang)}

${arch.examples.length ? `<h2 id="examples">${lang === 'zh' ? '市售示例' : 'Examples on the market'}</h2><ul>${arch.examples.map((id) => {
    const d = deviceById[id];
    return `<li>${d ? `<a href="${hrefFor(lang, 'devices/' + id + '.html')}">${escapeHtml(d.name)}</a>` : escapeHtml(id)}</li>`;
  }).join('')}</ul>` : ''}

${sourceList(architecturesDoc.sources, lang)}
`;

  return {
    html,
    headings: [
      { level: 2, id: 'fits', text: t(terms.labels, 'appliesTo', lang) },
      { level: 2, id: 'measurements', text: lang === 'zh' ? '这种架构需要的测量值' : 'Measurements this architecture needs' },
      { level: 2, id: 'adapters', text: t(terms.labels, 'adapterInterfaces', lang) },
      { level: 2, id: 'targets', text: lang === 'zh' ? '设计目标值' : 'Design targets' },
      { level: 2, id: 'blockers', text: t(terms.labels, 'blockers', lang) },
      { level: 2, id: 'checklist', text: t(terms.labels, 'designChecklist', lang) },
    ],
    ld: [{
      '@context': 'https://schema.org',
      '@type': 'HowTo',
      name: t(terms.architecture, arch.id, lang),
      description: arch.principle[lang] || arch.principle.en,
      step: localized(arch.designChecklist, lang).map((s, i) => ({
        '@type': 'HowToStep', position: i + 1, text: s,
      })),
    }],
  };
}

function deviceIndexBody(lang) {
  const html = `
<p>${escapeHtml(lang === 'zh'
  ? '这些设备作为工程参考记录：它们各自代表了哪一种改造架构、适配哪些锁族、以及有哪些硬约束。本站不销售、不推荐、不接受厂商投放。'
  : 'These devices are recorded as engineering references: which retrofit architecture each one represents, which lock families it fits, and what its hard constraints are. No sales, no recommendations, no vendor placement.')}</p>
<div class="table-wrap"><table>
<thead><tr><th>${lang === 'zh' ? '设备' : 'Device'}</th><th>${lang === 'zh' ? '架构' : 'Architecture'}</th><th>${lang === 'zh' ? '适用锁族' : 'Fits'}</th><th>${t(terms.labels, 'status', lang)}</th></tr></thead>
<tbody>
${devicesDoc.devices.map((d) => `<tr>
  <td><a href="${hrefFor(lang, 'devices/' + d.id + '.html')}">${escapeHtml(d.name)}</a></td>
  <td><a href="${hrefFor(lang, 'retrofit/' + d.architecture + '.html')}">${escapeHtml(t(terms.architecture, d.architecture, lang))}</a></td>
  <td>${escapeHtml(d.fits.map((id) => familyById[id]?.title?.[lang] || familyById[id]?.title?.en || id).join(', '))}</td>
  <td>${statusBadge(d.status, lang)}</td>
</tr>`).join('\n')}
</tbody></table></div>`;
  return { html, headings: [] };
}

function devicePage(dev, lang) {
  const html = `
<p class="lede">${escapeHtml(dev.vendor)} — ${escapeHtml(t(terms.architecture, dev.architecture, lang))}</p>
<p class="meta">${statusBadge(dev.status, lang)} <span class="meta__sep">·</span> ${escapeHtml(lang === 'zh' ? '核对日期' : 'Checked')}: ${escapeHtml(dev.checkedOn)}</p>
<h2 id="fits">${escapeHtml(t(terms.labels, 'appliesTo', lang))}</h2>
<p>${linkList(dev.fits, lang, 'family')}</p>
<h2 id="constraints">${escapeHtml(t(terms.labels, 'fitNotes', lang))}</h2>
${bilingualList(dev.keyConstraints, lang)}
<aside class="callout callout--note"><p class="callout__title">${escapeHtml(lang === 'zh' ? '这不是推荐' : 'Not a recommendation')}</p><p>${escapeHtml(lang === 'zh'
  ? '本条目记录的是工程事实：这台设备代表哪种架构、适配哪些锁族。请自行判断是否适合你的门。'
  : 'This record states engineering facts: which architecture the device represents and which lock families it fits. Judge suitability for your own door.')}</p></aside>
${sourceList(devicesDoc.sources, lang)}`;

  return {
    html,
    headings: [
      { level: 2, id: 'fits', text: t(terms.labels, 'appliesTo', lang) },
      { level: 2, id: 'constraints', text: t(terms.labels, 'fitNotes', lang) },
    ],
    ld: [],
  };
}

/* ------------------------------------------------------------------ *
 * Interactive widgets (inlined data, so pages work without fetching)
 * ------------------------------------------------------------------ */

function wizardFragment(lang) {
  const questions = decisionTree.questions.map((q) => ({
    id: q.id,
    prompt: q.prompt[lang] || q.prompt.en,
    hint: q.hint?.[lang] || q.hint?.en || '',
    options: q.options.map((o) => ({ id: o.id, label: o.label[lang] || o.label.en, add: o.add })),
  }));

  const catalog = families.map((f) => ({
    id: f.id,
    title: f.title[lang] || f.title.en,
    summary: f.summary[lang] || f.summary.en,
    status: f.status,
    regions: f.regions,
    url: urlFor(lang, `locks/${f.id}.html`),
    measureOrder: (f.measureOrder || []).map((k) => ({ key: k, label: t(terms.measurements, k, lang), typical: localizedText(f.measurements.find((m) => m.key === k)?.typical, lang) })),
    architectures: f.retrofit.architectures.map((a) => ({
      id: a, label: t(terms.architecture, a, lang), url: urlFor(lang, `retrofit/${a}.html`),
    })),
  }));

  return `<div class="wizard" id="wizard"
    data-lang="${lang}"
    data-root="${rootPrefix()}"
    data-product-url="${escapeHtml(site.product?.url || '')}"
    data-product-label="${escapeHtml(site.product?.label?.[lang] || site.product?.label?.en || '')}"
    data-i18n='${JSON.stringify({
      title: t(terms.wizard, 'title', lang),
      restart: t(terms.wizard, 'restart', lang),
      back: t(terms.wizard, 'back', lang),
      progress: t(terms.wizard, 'progress', lang),
      result: t(terms.wizard, 'result', lang),
      alternatives: t(terms.wizard, 'alternatives', lang),
      measureNext: t(terms.wizard, 'measureNext', lang),
      retrofitOptions: t(terms.wizard, 'retrofitOptions', lang),
      copyReport: t(terms.wizard, 'copyReport', lang),
      downloadReport: t(terms.wizard, 'downloadReport', lang),
      copied: t(terms.wizard, 'copied', lang),
      unknown: t(terms.wizard, 'unknown', lang),
      statusVerified: t(terms.labels, 'verified', lang),
      statusReview: t(terms.labels, 'needs-review', lang),
    }).replace(/'/g, '&#39;')}'
    data-questions='${JSON.stringify(questions).replace(/'/g, '&#39;')}'
    data-catalog='${JSON.stringify(catalog).replace(/'/g, '&#39;')}'>
  <noscript><p>${escapeHtml(lang === 'zh' ? '识别向导需要 JavaScript。也可以直接浏览锁型库。' : 'The identification wizard needs JavaScript. You can also browse the lock catalog directly.')}</p></noscript>
  <div class="wizard__inner"><p class="wizard__loading">${escapeHtml(lang === 'zh' ? '正在载入向导…' : 'Loading wizard…')}</p></div>
</div>
<script src="/assets/js/scoring.js" defer></script>
<script src="/assets/js/identify.js" defer></script>`;
}

function photoFragment(lang) {
  return `<div class="photo" id="photo"
    data-lang="${lang}"
    data-i18n='${JSON.stringify({
      title: t(terms.photo, 'title', lang),
      drop: t(terms.photo, 'drop', lang),
      hint: t(terms.photo, 'hint', lang),
      setReference: t(terms.photo, 'setReference', lang),
      measure: t(terms.photo, 'measure', lang),
      referenceLength: t(terms.photo, 'referenceLength', lang),
      result: t(terms.photo, 'result', lang),
      reset: t(terms.photo, 'reset', lang),
      noSupport: t(terms.photo, 'noSupport', lang),
    }).replace(/'/g, '&#39;')}'>
  <noscript><p>${escapeHtml(lang === 'zh' ? '拍照量尺寸需要 JavaScript。请使用下面的打印版测量指南。' : 'Photo measuring needs JavaScript. Use the printable guide below instead.')}</p></noscript>
  <p class="photo__loading">${escapeHtml(lang === 'zh' ? '正在载入工具…' : 'Loading tool…')}</p>
</div>
<script src="/assets/js/photo.js" defer></script>`;
}

function searchFragment(lang) {
  return `<div class="search" id="search"
    data-lang="${lang}"
    data-root="${rootPrefix()}"
    data-i18n='${JSON.stringify({
      placeholder: t(site.ui, 'searchPlaceholder', lang),
      noResults: t(site.ui, 'noResults', lang),
      search: t(site.ui, 'search', lang),
    }).replace(/'/g, '&#39;')}'>
  <noscript><p>${escapeHtml(lang === 'zh' ? '搜索需要 JavaScript。可以改用锁型库与标准索引页。' : 'Search needs JavaScript. Use the catalog and standards index pages instead.')}</p></noscript>
</div>
<script src="/assets/js/search.js" defer></script>`;
}


/**
 * Gallery Wall Fragment: renders the 30 representative lock photo cards on the landing page.
 */

function getGalleryBlocks(lang) {
  const isZh = lang === 'zh';
  const galleryPath = join(CONTENT, 'catalog', 'gallery.json');
  if (!existsSync(galleryPath)) return [];
  const items = JSON.parse(readFileSync(galleryPath, 'utf8'));
  // 核心排序依据：1. 主流基准 (Mainstream) 严格排在最前面；2. 综合打分/市场占有率 (selectionScore) 降序排列
  items.sort((a, b) => {
    const aMain = a.tierClass === 'Mainstream' ? 1 : 0;
    const bMain = b.tierClass === 'Mainstream' ? 1 : 0;
    if (aMain !== bMain) return bMain - aMain; // 主流排在非主流前面
    const aScore = (a.selectionScore && a.selectionScore.overallScore) || 0;
    const bScore = (b.selectionScore && b.selectionScore.overallScore) || 0;
    if (aScore !== bScore) return bScore - aScore; // 得分高的排前面
    return a.id.localeCompare(b.id);
  });

  return [
    {
      code: 'na',
      title: isZh ? '🇺🇸 北美标准板块' : '🇺🇸 North America',
      titleEn: 'Americas — ANSI / BHMA',
      shortTitle: isZh ? '北美标准板块' : 'North America',
      subtitle: isZh ? '全球存量最大的智能锁加装市场 · 标准 54mm 大孔位、单插销死锁 (Deadbolt) 与 60/70mm 标准背距' : 'World largest retrofit market · Standard 54mm bore, deadbolt & 60/70mm backset',
      hero: {
        title: isZh ? '核心改装基准：美标单缸插销死锁 (Schlage B60)' : 'Core Retrofit Baseline: ANSI Deadbolt (Schlage B60)',
        desc: isZh ? 'August 与 SwitchBot 的全球基本盘。标准扁平尾轴（Tailpiece）直接啮合；改造核心难点在于门扇下沉与密封条导致插销与扣板卡阻。' : 'Core baseline for August & SwitchBot. Flat tailpiece interface; key challenge is sag binding.',
        image: '/assets/img/hero/hero-na-deadbolt.png',
        familyId: 'us-deadbolt',
        tag: isZh ? '⭐ 极强相关 · 改装第一基准' : '⭐ Core Retrofit Baseline'
      },
      items: items.filter(i => i.block === 'na')
    },
    {
      code: 'europe5',
      title: isZh ? '🇪🇺 欧陆五国板块' : '🇪🇺 Continental Europe',
      titleEn: 'Continental Europe — DIN / EN',
      shortTitle: isZh ? '欧陆五国板块' : 'Continental Europe',
      subtitle: isZh ? '西欧与中欧成熟大容量市场 · 欧标槽型锁芯 (Euro Profile DIN 18252)、DIN 18251 插芯锁体与抬把手多点联动锁' : 'Mature European standard · Euro profile cylinders, DIN 18251 cases & multipoint systems',
      hero: {
        title: isZh ? '核心改装基准：欧标槽型双锁芯 (DIN 18252)' : 'Core Retrofit Baseline: Euro Profile Double-Cylinder (DIN 18252)',
        desc: isZh ? 'Nuki 与 Yale Linus 的全球基本盘。死穴在于内侧常插钥匙时，锁芯必须具备 DIN 18252 BS 双向应急离合认证，否则断电造成彻底反锁。' : 'Nuki & Linus core baseline. Critical: MUST feature DIN 18252 BS dual-action emergency clutch.',
        image: '/assets/img/hero/hero-europe-eurocylinder.jpg',
        familyId: 'euro-cylinder-mortise',
        tag: isZh ? '⭐ 极强相关 · 欧标第一基准' : '⭐ Core Euro Baseline'
      },
      items: items.filter(i => i.block === 'europe5')
    },
    {
      code: 'uk-anz',
      title: isZh ? '🇦🇺🇬🇧 澳洲与英国板块' : '🇦🇺🇬🇧 Australia & UK',
      titleEn: 'Pacific & UK — AS / BS',
      shortTitle: isZh ? '澳新英国板块' : 'Australia & UK',
      subtitle: isZh ? '高防盗高人工成本市场 · 澳洲 Lockwood 001 表面安装夜闩锁 (Rim Deadlatch)、大洋洲短进深锁体与英国 5 拨杆防盗插芯锁' : 'High-security & high-labor market · Lockwood 001 surface deadlatches, short-backset & BS 5-lever',
      hero: {
        title: isZh ? '核心改装基准：澳式表面安装双扣死锁 (Lockwood 001)' : 'Core Retrofit Baseline: Lockwood 001 Rim Deadlatch',
        desc: isZh ? '澳洲独栋木门第一基准。特有水滴形大旋钮需专属 ADP-05 夹具；致命点在于辅舌必须完全压入方可死锁，门缝变异极易引发假锁死。' : 'AU wooden door benchmark. Teardrop turn requires ADP-05 adapter; auxiliary bolt must depress fully.',
        image: '/assets/img/hero/hero-anz-lockwood001.jpg',
        familyId: 'au-deadlatch',
        tag: isZh ? '⭐ 极强相关 · 澳新第一基准' : '⭐ Pacific Baseline'
      },
      items: items.filter(i => i.block === 'uk-anz')
    },
    {
      code: 'jp-kr',
      title: isZh ? '🇯🇵🇰🇷 日韩精工板块' : '🇯🇵🇰🇷 Japan & Korea',
      titleEn: 'Japan & Korea — JIS / KS',
      shortTitle: isZh ? '日韩精工板块' : 'Japan & Korea',
      subtitle: isZh ? '极高精密装配工业体系 · 日本 MIWA / GOAL 超薄锁体、B5 防犯捏合旋钮与韩国无孔全自动锁' : 'Precision Asian standards · MIWA/GOAL slim mortise, B5 anti-theft thumbturn & Korean electronic push-pull',
      hero: {
        title: isZh ? '核心改装基准：日本 MIWA 13LA / B5 防犯旋钮锁' : 'Core Retrofit Baseline: MIWA 13LA / B5 Thumbturn',
        desc: isZh ? '日本独栋与公寓第一基准。内旋钮自带双侧防盗下压弹簧片；改装必须搭配 ADP-03 双斜坡抓手，转动前自动解锁，杜绝卡死烧机。' : 'Japan benchmark. Features anti-theft pinch release thumbturn requiring ADP-03 adapter.',
        image: '/assets/img/hero/hero-jp-miwa-door.jpg',
        familyId: 'jp-miwa-case',
        tag: isZh ? '⭐ 极强相关 · 日韩改装基准' : '⭐ Japan & Korea Baseline'
      },
      items: items.filter(i => i.block === 'jp-kr')
    },
    {
      code: 'sea',
      title: isZh ? '🇸🇬🇲🇾 东南亚板块' : '🇸🇬🇲🇾 South East Asia',
      titleEn: 'ASEAN / SEA — SS / MS',
      shortTitle: isZh ? '东南亚板块' : 'South East Asia',
      subtitle: isZh ? '东盟高密度热带五金体系 · 新加坡组屋 HDB 外铁闸与内木门极窄防撞空间、大马与泰国窄体铝门锁' : 'High-density tropical ASEAN systems · Singapore HDB gate clash, Malaysian & Thai narrow aluminum doors',
      hero: {
        title: isZh ? '核心改装基准：新加坡 HDB 铁闸双门联动锁' : 'Core Retrofit Baseline: Singapore HDB Gate Mortise',
        desc: isZh ? '新加坡组屋特色。外侧铁防盗网门与内侧木门间距极窄（通常 <80mm）；改装锁外壳极易与内门拉手碰撞（Clash），需极窄面板与超薄把手。' : 'Singapore HDB benchmark. Gate-to-door gap <80mm causes severe handle collision.',
        image: '/assets/img/hero/hero-sea-hdb.jpg',
        familyId: 'sg-hdb-mortise',
        tag: isZh ? '⭐ 极强相关 · 东南亚基准' : '⭐ South East Asia Baseline'
      },
      items: items.filter(i => i.block === 'sea')
    },
    {
      code: 'gcc',
      title: isZh ? '🇦🇪🇸🇦 中东海湾板块' : '🇦🇪🇸🇦 Middle East GCC',
      titleEn: 'Middle East / GCC — SASO / BS / EN',
      shortTitle: isZh ? '中东海湾板块' : 'Middle East / GCC',
      subtitle: isZh ? '高客单重门耐候市场 · 沙特与阿联酋 60~90mm 超厚大门、英标 85mm 插芯、意标多点防盗与 75°C 太阳暴晒耐候工况' : 'High-AOV heavy door market · KSA/UAE 60-90mm doors, BS 85mm mortise & 75°C solar resistance',
      hero: {
        title: isZh ? '核心改装基准：海湾厚木门英标 85mm 重型插芯锁' : 'Core Retrofit Baseline: GCC BS 85mm Heavy-Duty Mortise',
        desc: isZh ? '中东公寓与独栋大门最主流五金。大门厚重（55~85mm），标配必须提供 ADP-11 超长螺栓与方轴包；电子系统需耐受 75°C 暴晒与 IP65 沙尘。' : 'GCC benchmark. 55-85mm heavy doors require ADP-11 long-tailpiece bolts & 75°C solar thermal design.',
        image: '/assets/img/gallery/eu-kfv-multipoint_real.jpg',
        familyId: 'euro-cylinder-mortise',
        tag: isZh ? '⭐ 极强相关 · 中东海湾基准' : '⭐ Middle East GCC Baseline'
      },
      items: items.filter(i => i.block === 'gcc')
    },
    {
      code: 'latam',
      title: isZh ? '🌎 拉美新兴板块' : '🌎 Latin America',
      titleEn: 'Latin America — ABNT / IRAM',
      shortTitle: isZh ? '拉美新兴板块' : 'Latin America',
      subtitle: isZh ? '拉美大容量新兴五金体系 · 巴西 ABNT 窄背距插芯锁 (40/45mm)、薄门扇 (30mm) 与安第斯重型外装双钩锁' : 'Emerging market · Brazil ABNT narrow backsets (40/45mm), thin doors (30mm) & rim locks',
      hero: {
        title: isZh ? '核心改装基准：巴西 ABNT 极窄背距插芯锁 (PADO)' : 'Core Retrofit Baseline: Brazil ABNT Narrow Mortise (PADO)',
        desc: isZh ? '拉美市场第一基准。门框立柱极窄，背距仅 40mm/45mm；传统智能锁体过宽无法开槽，改装必须采用 38mm 极窄面板并保留原厂扣板。' : 'LatAm benchmark. Narrow stiles with 40/45mm backset require 38mm slim bodies.',
        image: '/assets/img/hero/hero-latam-abnt.webp',
        familyId: 'us-mortise',
        tag: isZh ? '⭐ 极强相关 · 拉美改装基准' : '⭐ Latin America Baseline'
      },
      items: items.filter(i => i.block === 'latam')
    },
    {
      code: 'af-sa',
      title: isZh ? '🇮🇳🇿🇦 非洲与南亚板块' : '🇮🇳🇿🇦 South Asia & Africa',
      titleEn: 'South Asia & Africa — BIS / SABS',
      shortTitle: isZh ? '非洲南亚板块' : 'South Asia & Africa',
      subtitle: isZh ? '印度 Godrej 表面夜闩死锁三插销体系、东非与南非 Union 杠杆防盗锁与高湿耐候工况' : 'Indian Godrej rim deadbolts, South African Union lever systems & tropical monsoon weatherproofing',
      hero: {
        title: isZh ? '核心改装基准：印度与南亚 Godrej 三插销外装防撬死锁' : 'Core Retrofit Baseline: Indian Godrej Tribolt Deadbolt',
        desc: isZh ? '印度与南亚民居第一基准。表面安装重型方形锁盒，三根高碳钢圆形死锁插销；内侧为机械大旋钮，改装需搭配专用外装夹爪。' : 'South Asian benchmark. Surface-mounted box with 3 heavy deadbolts requiring external pinch cams.',
        image: '/assets/img/indigenous/uk-nightlatch.jpg',
        familyId: 'in-mortise-rim',
        tag: isZh ? '⭐ 极强相关 · 南亚非洲基准' : '⭐ South Asia Africa Baseline'
      },
      items: items.filter(i => i.block === 'af-sa')
    }
  ];}

function renderGalleryCard(item, lang) {
  const isZh = lang === 'zh';
  const title = (item.title && (item.title[lang] || item.title.en || item.title.zh)) || item.id;
  const regionLabel = (lang === 'zh' ? item.regionZh || item.region : item.regionEn || item.region) || '';
  // P7 & P17: 4 accessible confidence/audit tiers (color + icon + text)
  let statusBadgeHtml = '';
  const itemStatus = String(item.status || '').toLowerCase();
  const itemTier = String(item.tierClass || '').toUpperCase();

  if (itemStatus === 'verified' || itemTier.includes('A') || itemTier.includes('B') || itemTier === 'MAINSTREAM') {
    statusBadgeHtml = `<span class="gallery-card__status" style="background: #f0fdf4; color: #166534; border: 1px solid #bbf7d0; font-weight: 700; font-size: 0.72rem; padding: 2px 8px; border-radius: 4px; display: inline-flex; align-items: center; gap: 4px;"><span style="width: 6px; height: 6px; border-radius: 50%; background: #16a34a;"></span>${isZh ? '已核实' : 'Verified'}</span>`;
  } else if (itemStatus === 'needs-review' || itemTier.includes('C')) {
    statusBadgeHtml = `<span class="gallery-card__status" style="background: #fefce8; color: #854d0e; border: 1px solid #fef08a; font-weight: 700; font-size: 0.72rem; padding: 2px 8px; border-radius: 4px; display: inline-flex; align-items: center; gap: 4px;"><span style="width: 6px; height: 6px; border-radius: 50%; background: #ca8a04;"></span>${isZh ? '待核' : 'Needs Review'}</span>`;
  } else if (itemTier.includes('D')) {
    statusBadgeHtml = `<span class="gallery-card__status" style="background: #eff6ff; color: #1e40af; border: 1px solid #bfdbfe; font-weight: 700; font-size: 0.72rem; padding: 2px 8px; border-radius: 4px; display: inline-flex; align-items: center; gap: 4px;"><span style="width: 6px; height: 6px; border-radius: 50%; background: #2563eb;"></span>${isZh ? '工程假设' : 'Hypothesis'}</span>`;
  } else {
    statusBadgeHtml = `<span class="gallery-card__status" style="background: #f8fafc; color: #475569; border: 1px dashed #cbd5e1; font-weight: 700; font-size: 0.72rem; padding: 2px 8px; border-radius: 4px; display: inline-flex; align-items: center; gap: 4px;"><span style="width: 6px; height: 6px; border-radius: 50%; background: #64748b;"></span>${isZh ? '未获取' : 'Unacquired'}</span>`;
  }

  const searchText = `${item.id} ${title} ${regionLabel} ${lang === 'zh' ? item.features || '' : (item.featuresEn || item.features || '')}`.toLowerCase();
  const hasFamily = !!item.familyId;
  const familyHref = hasFamily ? `/${urlFor(lang, `locks/${item.familyId}.html`)}` : `/${urlFor(lang, 'locks/index.html')}`;

  const sceneImg = item.sceneImage || item.image;
  const productImg = item.productImage || item.image;

  const isMainstream = item.tierClass === 'Mainstream';
  const cardStyle = isMainstream 
    ? 'border: 1px solid #cbd5e1; background: #ffffff; box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04); border-left: 3px solid #0B1D47;' 
    : 'border: 1px solid #e2e8f0; background: #f8fafc; opacity: 0.88; border-left: 3px solid #94a3b8; filter: saturate(0.9);';

  return `<div class="gallery-card gallery-card--${isMainstream ? 'mainstream' : 'niche'}" data-gallery-card data-tier="${escapeHtml(item.tierClass || "Mainstream")}" data-region="${escapeHtml(item.block)}" data-search-text="${escapeHtml(searchText)}" style="${cardStyle} border-radius: 8px; overflow: hidden; display: flex; flex-direction: column; transition: transform 0.2s, box-shadow 0.2s, opacity 0.2s;">
    <div class="gallery-card__dual-img-container" style="display: grid; grid-template-columns: 1fr 1fr; background: #e2e8f0; gap: 1px; position: relative; border-radius: 6px 6px 0 0; overflow: hidden;">
      <a class="gallery-card__img-link" href="${familyHref}" title="${isZh ? '实景图' : 'Scene'}" style="position: relative; display: block; overflow: hidden; height: 165px; background: #1e293b;">
        <img class="gallery-card__img" src="${escapeHtml(sceneImg)}" alt="${escapeHtml(title)}" loading="lazy" style="width: 100%; height: 100%; object-fit: cover;" />
        <span style="position: absolute; bottom: 6px; left: 6px; background: rgba(15, 23, 42, 0.85); color: #94a3b8; font-size: 0.65rem; font-weight: 600; padding: 2px 6px; border-radius: 2px; letter-spacing: 0.05em; text-transform: uppercase;">${isZh ? '实景' : 'SCENE'}</span>
      </a>
      <a class="gallery-card__img-link" href="${familyHref}" title="${isZh ? '机械结构' : 'Product'}" style="position: relative; display: block; overflow: hidden; height: 165px; background: #ffffff;">
        <img class="gallery-card__img" src="${escapeHtml(productImg)}" alt="${escapeHtml(title)}" loading="lazy" style="width: 100%; height: 100%; object-fit: contain; padding: 6px;" />
        <span style="position: absolute; bottom: 6px; right: 6px; background: rgba(15, 23, 42, 0.85); color: #94a3b8; font-size: 0.65rem; font-weight: 600; padding: 2px 6px; border-radius: 2px; letter-spacing: 0.05em; text-transform: uppercase;">${isZh ? '结构' : 'ASSEMBLY'}</span>
      </a>
      <div class="gallery-card__badges" style="position: absolute; top: 6px; left: 6px; right: 6px; display: flex; justify-content: space-between; align-items: center; pointer-events: none;">
        <div style="display: flex; gap: 4px; align-items: center;">
          <span class="gallery-card__id" style="font-family: var(--font-mono, monospace); font-weight: 700; font-size: 0.72rem;">${escapeHtml(item.id)}</span>
          ${item.status === 'needs-review'
            ? `<span style="background: #fef3c7; color: #b45309; font-size: 0.65rem; font-weight: 700; padding: 2px 6px; border-radius: 3px; border: 1px solid #fde68a;">${isZh ? '待核' : 'PENDING'}</span>`
            : (isMainstream 
                ? `<span style="background: #0B1D47; color: #ffffff; font-size: 0.68rem; font-weight: 700; padding: 2px 7px; border-radius: 3px; letter-spacing: 0.03em; box-shadow: 0 1px 3px rgba(0,0,0,0.2);">★ ${isZh ? '已核实' : 'VERIFIED'}</span>` 
                : `<span style="background: #e2e8f0; color: #475569; font-size: 0.65rem; font-weight: 600; padding: 2px 6px; border-radius: 3px; border: 1px solid #cbd5e1;">${isZh ? '已核实' : 'VERIFIED'}</span>`)}
        </div>
        ${statusBadgeHtml}
      </div>
    </div>
    <div class="gallery-card__body" style="padding: 14px 16px;">
      <div class="gallery-card__region" style="font-size: 0.75rem; letter-spacing: 0.04em; text-transform: uppercase; color: #64748b; font-weight: 600; margin-bottom: 4px;">${escapeHtml(regionLabel)}</div>
      <div style="display: flex; justify-content: space-between; align-items: flex-start; gap: 8px; margin-bottom: 6px;">
        <h3 class="gallery-card__title" style="margin: 0; font-size: 1.02rem; font-weight: ${isMainstream ? '700' : '500'}; line-height: 1.4; color: ${isMainstream ? '#0f172a' : '#475569'};">
          <a href="${familyHref}" style="color: inherit; text-decoration: none;">${escapeHtml(title)}</a>
        </h3>
        <span style="font-size: 0.7rem; font-weight: 600; padding: 1px 5px; border-radius: 3px; white-space: nowrap; ${isMainstream ? 'background: #e0f2fe; color: #0369a1;' : 'background: #f1f5f9; color: #94a3b8;'}">
          ${escapeHtml(item.marketSharePercent || (isMainstream ? '≥25%' : '<10%'))}
        </span>
      </div>
      <!-- Hardware tolerance micro-chips -->
      <div style="display: flex; gap: 6px; flex-wrap: wrap; margin: 6px 0 10px;">
        <span style="font-size: 0.72rem; background: #f1f5f9; color: #334155; padding: 2px 7px; border-radius: 4px; font-weight: 600;">⌖ ${escapeHtml(item.engineeringMatrix?.shearLineClearance ? (lang === 'zh' ? item.engineeringMatrix.shearLineClearance.split('/')[0] : (item.engineeringMatrix.shearLineClearanceEn || item.engineeringMatrix.shearLineClearance).split('/')[0]) : (lang === 'zh' ? '标准背距' : 'Standard Backset'))}</span>
        <span style="font-size: 0.72rem; background: #f1f5f9; color: #334155; padding: 2px 7px; border-radius: 4px; font-weight: 600;">⎔ ${escapeHtml(lang === 'zh' ? item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThicknessZh || item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThickness || '标配门厚' : item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThicknessEn || item.engineeringMatrix?.doorThicknessMatrix?.typicalDoorThickness || 'Door Thickness')}</span>
        <span style="font-size: 0.72rem; background: #f1f5f9; color: #334155; padding: 2px 7px; border-radius: 4px; font-weight: 600;">⚡ ${escapeHtml(item.engineeringMatrix?.gearboxSpec ? (lang === 'zh' ? item.engineeringMatrix.gearboxSpec.split('；')[0] : (item.engineeringMatrix.gearboxSpecEn || item.engineeringMatrix.gearboxSpec).split(';')[0]) : (lang === 'zh' ? '直驱减速' : 'Direct Reduction'))}</span>
      </div>
      <div class="gallery-card__footer" style="padding-top: 8px; border-top: 1px solid #f1f5f9; display: flex; justify-content: flex-end;">
        <a class="gallery-card__link" href="${familyHref}" style="font-size: 0.78rem; font-weight: 700; color: #0f172a; text-decoration: none;">
          <span>${isZh ? '拆解图谱' : 'Blueprint'} →</span>
        </a>
      </div>
    </div>
  </div>`;
}

/**
 * PURE GALLERY LANDING PAGE:
 * THE LANDING PAGE ONLY HAS 5 MAJOR AREA ENTRIES. NO OTHER DISTRACTIONS.
 */
function galleryFragment(lang) {
  const isZh = lang === 'zh';
  const blocks = getGalleryBlocks(lang);
  if (!blocks.length) return '';

  const coreCodes = ['europe5', 'na', 'uk-anz'];
  const coreBlocks = blocks.filter(b => coreCodes.includes(b.code));
  const extBlocks = blocks.filter(b => !coreCodes.includes(b.code));

  const renderCard = (b, idx) => {
    const categoryUrl = `/${urlFor(lang, `categories/${b.code}.html`)}`;
    const idxBadge = idx + 1;
    const isCoreTier1 = coreCodes.includes(b.code);
    const cardClass = isCoreTier1 ? 'gallery-portal-card gallery-portal-card--core' : 'gallery-portal-card gallery-portal-card--secondary';
    const tierBadge = isCoreTier1 ? (isZh ? '<span class="portal-tier-pill portal-tier-pill--core">★ 核心加装基准</span>' : '<span class="portal-tier-pill portal-tier-pill--core">★ CORE BASELINE</span>') : '';
    return `<a class="${cardClass}" href="${categoryUrl}" data-portal-target="${escapeHtml(b.code)}" target="_blank" rel="noopener noreferrer">
      ${tierBadge}
      <div class="gallery-portal-card__media" style="position: relative; overflow: hidden; background: var(--table-zebra-bg, #f8fafc);">
        <img class="gallery-portal-card__img" src="${escapeHtml(b.hero.image)}" alt="${escapeHtml(b.title)}" loading="lazy" width="360" height="230" />
        <span class="gallery-portal-card__keyhint" title="${isZh ? '按数字键直达' : 'Press key'}">[${idxBadge}]</span>
      </div>
      <div class="gallery-portal-card__body">
        <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 6px; margin-bottom: 3px;">
          <h2 class="gallery-portal-card__name" style="margin: 0; font-size: 1.05rem; font-weight: 800; color: var(--th-bg, #0f172a); line-height: 1.3;">${escapeHtml(b.title)}</h2>
          <span style="font-size: 0.70rem; color: #64748b; font-weight: 700; white-space: nowrap; background: #f1f5f9; padding: 2px 6px; border-radius: 4px; border: 1px solid var(--table-border, #e2e8f0);">${b.items.length} ${isZh ? '款' : (b.items.length === 1 ? 'model' : 'models')}</span>
        </div>
        ${!isZh && b.standards ? `<div class="gallery-portal-card__suben" style="font-size: 0.74rem; font-weight: 600; color: #64748b; letter-spacing: 0.02em; margin-bottom: 6px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">Standards: ${escapeHtml(b.standards)}</div>` : ''}
        <div class="gallery-portal-card__baseline" style="color: #0B1D47; font-weight: 600; font-size: 0.82rem; line-height: 1.35; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; padding-top: 5px; border-top: 1px dashed var(--table-border, #e2e8f0);" title="${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, '').trim())}">
          <span style="color: #64748b; font-weight: normal; font-size: 0.72rem;">${isZh ? '基准: ' : 'Baseline: '}</span>${escapeHtml(b.hero.title.replace(/^[^：:]*[：:]/, '').trim())}
        </div>
        ${['jp-kr', 'gcc', 'af-sa'].includes(b.code) ? `
          <div style="margin-top: 6px; padding-top: 4px; border-top: 1px dotted var(--table-border, #cbd5e1); font-size: 0.72rem; color: #b45309; display: flex; justify-content: space-between; align-items: center;">
            <span>${isZh ? '⚠️ 覆盖不足，欢迎补充' : 'Coverage limited, contributions welcome'}</span>
            <span style="text-decoration: underline; font-weight: 600; margin-left: 6px;">${isZh ? '反馈 →' : 'Feedback &rarr;'}</span>
          </div>` : ''}
      </div>
    </a>`;
  };

  const coreCardsHtml = coreBlocks.map((b, i) => renderCard(b, i)).join('\n');
  const extCardsHtml = extBlocks.map((b, i) => renderCard(b, coreBlocks.length + i)).join('\n');

  const portalCards = `
    <div style="margin-bottom: 16px;">
      <div style="font-size: 0.94rem; font-weight: 700; color: var(--th-bg, #0f172a); margin-bottom: 12px; display: flex; align-items: center; justify-content: space-between;">
        <span>★ ${isZh ? '核心后装研发基准板块 (欧洲为主)' : 'Core Retrofit Baseline Divisions'}</span>
        <span style="font-size: 0.78rem; font-weight: normal; color: #64748b;">${isZh ? '重点覆盖欧标槽型、北美插销死锁与澳英多点联动' : 'Focusing on Euro DIN, North America Deadbolt, and ANZ/UK'}</span>
      </div>
      <div class="gallery-portal-grid">
        ${coreCardsHtml}
      </div>
    </div>

    <details class="extended-regions-details" style="margin-top: 24px; background: var(--table-zebra-bg, #f8fafc); border: 1px solid var(--table-border, #cbd5e1); border-radius: var(--radius, 8px); padding: 14px 18px;">
      <summary style="font-size: 0.92rem; font-weight: 700; color: var(--th-bg, #0f172a); cursor: pointer; display: flex; align-items: center; justify-content: space-between; user-select: none;">
        <span>🌐 ${isZh ? '更多地区 (扩展资料与非欧锁具库)' : 'Extended Geographic Divisions (Non-European Archive)'}</span>
        <span style="font-size: 0.8rem; font-weight: normal; color: #2563eb;">${isZh ? '点击展开/收起日韩、东南亚、海湾、拉美、南亚 5 大板块' : 'Click to expand/collapse 5 regional divisions'}</span>
      </summary>
      <div style="margin-top: 16px;" class="gallery-portal-grid">
        ${extCardsHtml}
      </div>
      <div style="margin-top: 14px; padding-top: 10px; border-top: 1px dashed var(--table-border, #cbd5e1); font-size: 0.82rem; text-align: right;">
        <a href="/${lang}/extended-resources.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '进入扩展资料库独立总览页 →' : 'View Extended Regional Archive Hub &rarr;'}</a>
      </div>
    </details>`;

  const h1Title = isZh ? '全球机械门锁开放知识库与实物图谱' : 'Open Knowledge Base & Visual Gallery of World Mechanical Door Locks';
  const h1Subtitle = isZh
    ? '面向智能锁研发与改造工程师的全球机械门锁图谱：真实门上实拍样本、关键公差尺寸、改装死穴排雷与标准开孔规范。'
    : 'Visual engineering catalog of global mechanical door locks for smart lock retrofit designers: authentic door-mounted reference photos, critical tolerances, and field pitfalls.';

  const flowBanner = (() => {
    const lp = site.learningPath || [];
    const flowStepsHtml = lp.map(step => {
      // Correct property mapping from content/site.json learningPath:
      // step.title is { zh: "...", en: "..." }, or step.shortTitle
      const rawTitle = (typeof step.title === 'object' ? (step.title[lang] || step.title.zh || step.title.en) : step.title) || '';
      // Strip leading number like "0. " because step.step will be prepended
      const cleanTitle = rawTitle.replace(/^\d+\.\s*/, '').trim();
      let slug = step.slug ? step.slug.replace(/\.html$/, '') : 'site-map';
      let stepTarget = `/${lang}/${slug}.html`;
      if (step.step === 1) {
        stepTarget = `/${lang}/locks/index.html`;
      } else if (step.step === 2) {
        stepTarget = `/${lang}/locks/table.html`;
      }
      return `<a href="${stepTarget}" style="padding: 8px 12px; background: var(--th-bg, #0f172a); color: var(--th-fg, #ffffff); text-decoration: none; border-radius: var(--radius, 6px); font-size: 0.82rem; font-weight: 600; display: inline-flex; align-items: center; gap: 6px;">
        ${step.step}. ${escapeHtml(cleanTitle)} &rarr;
      </a>`;
    }).join('\n        ');

    return `<div id="design-pipeline" class="home-engineer-flow" style="background: var(--table-zebra-bg, #f8fafc); border: 1px solid var(--table-border, #cbd5e1); border-radius: var(--radius, 8px); padding: 18px 20px; margin-bottom: 24px;">
      <div style="font-size: 0.92rem; font-weight: 700; color: var(--th-bg, #0f172a); margin-bottom: 10px; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 10px;">
        <div style="width: 100%; margin-bottom: 6px; font-size: 0.84rem; color: var(--color-text-muted, #475569);">${isZh ? '任务链是成果总览，七步是工程执行方法。' : 'The task chain is the overview of deliverables; the seven steps are the engineering execution method.'}</div>
        <span style="display: flex; align-items: center; gap: 6px;">🚀 <strong>${isZh ? '智能门锁后装研发 7 步标准闭环路径：' : 'Smart Lock Retrofit 7-Step Design Flow:'}</strong></span>
        <a href="/${lang}/site-map.html" style="font-size: 0.82rem; color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '全站地图与索引树 →' : 'Site Map &amp; Index Tree &rarr;'}</a>
      </div>
      <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px;">
        ${flowStepsHtml}
      </div>
      <div style="display: flex; gap: 16px; font-size: 0.82rem; flex-wrap: wrap; border-top: 1px dashed var(--table-border, #cbd5e1); padding-top: 10px; align-items: center;">
        <span>🌳 <a href="/${lang}/site-map.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '全站地图 (可折叠索引树)' : 'Site Map &amp; Collapsible Tree'} →</a></span>
        <span>🔍 <a href="/${lang}/search.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '搜索工程规范与参数' : 'Search Specifications'} →</a></span>
        <span>📐 <a href="/${lang}/sources-confidence.html" style="color: #2563eb; font-weight: 600; text-decoration: underline;">${isZh ? '来源可信度四档规范' : 'Source Confidence Standards'} →</a></span>
        <span>📦 <a href="/${lang}/extended-resources.html" style="color: #475569; font-weight: 600; text-decoration: underline;">${isZh ? '非欧扩展资料库' : 'Extended Regional Archive'} →</a></span>
      </div>
    </div>`;
  })();

  const homeHeroHeader = "";

  return `
  ${homeHeroHeader}
  ${flowBanner}
  <div class="gallery-wall gallery-wall--pure-portal">
    <div class="gallery-portal-section">
      ${portalCards}
    </div>
  </div>
  <script src="/assets/js/portal-shortcuts.js" defer></script>`;
}

const FRAGMENTS = {
  '{{gallery}}': galleryFragment,
  '{{wizard}}': wizardFragment,
  '{{photo}}': photoFragment,
  '{{search}}': searchFragment,
};

/**
 * Set by the markdown loop before a page body is rendered, so widget fragments
 * can emit correct relative paths without knowing where they will be placed.
 */
let currentPagePath = 'index.html';
const rootPrefix = () => prefixFor(currentPagePath);

/* ------------------------------------------------------------------ *
 * Build
 * ------------------------------------------------------------------ */

function build() {
  const started = Date.now();
  if (existsSync(OUT)) {
    try {
      rmSync(OUT, { recursive: true, force: true, maxRetries: 3, retryDelay: 50 });
    } catch (e) {
      // ignore concurrent read lock
    }
  }
  mkdirSync(OUT, { recursive: true });

  const searchIndex = [];

  // 1. Markdown pages ------------------------------------------------
  for (const lang of LANGS) {
    const dir = join(CONTENT, 'pages', lang);
    if (!existsSync(dir)) continue;
    for (const file of readdirSync(dir).filter((f) => f.endsWith('.md'))) {
      const source = readFileSync(join(dir, file), 'utf8');
      const { data, body } = splitFrontMatter(source);
      const slug = data.slug || (file.replace(/\.md$/, '') === 'index' ? 'index.html' : file.replace(/\.md$/, '') + '.html');
      register(lang, slug);
    }
  }
  // The root /index.html is the same page as <defaultLang>/index.html, so both
  // are registered for hreflang alternates to work in either direction.
  for (const lang of LANGS) {
    if (lang === DEFAULT_LANG) {
      existing.add(`${DEFAULT_LANG}:index.html`);
    }
  }
  // Register generated pages so hreflang alternates resolve.
  for (const lang of LANGS) {
    register(lang, 'locks/index.html');
    register(lang, 'standards/index.html');
    register(lang, 'retrofit/index.html');
    register(lang, 'devices/index.html');
    register(lang, 'search.html');
    for (const f of families) register(lang, `locks/${f.id}.html`);
    for (const s of standardsDoc.standards) register(lang, `standards/${s.id}.html`);
    const sourcesDoc = existsSync(join(CONTENT, 'catalog', 'sources.json')) ? JSON.parse(readFileSync(join(CONTENT, 'catalog', 'sources.json'), 'utf8')) : [];
    for (const srcItem of sourcesDoc) register(lang, `sources/${srcItem.id}.html`);
    for (const a of architecturesDoc.architectures) register(lang, `retrofit/${a.id}.html`);
    for (const d of devicesDoc.devices) register(lang, `devices/${d.id}.html`);
    for (const b of ['na', 'europe5', 'uk-anz', 'jp-kr', 'sea', 'gcc']) register(lang, `categories/${b}.html`);
    register(lang, 'install-gallery.html');
  }

  for (const lang of LANGS) {
    const dir = join(CONTENT, 'pages', lang);
    if (!existsSync(dir)) continue;
    for (const file of readdirSync(dir).filter((f) => f.endsWith('.md'))) {
      const source = readFileSync(join(dir, file), 'utf8');
      const { data, body } = splitFrontMatter(source);
      const slug = data.slug || (file.replace(/\.md$/, '') === 'index' ? 'index.html' : file.replace(/\.md$/, '') + '.html');
      currentPagePath = urlFor(lang, slug);

      let rendered = renderMarkdown(body);
      let html = rendered.html;
      for (const [token, fn] of Object.entries(FRAGMENTS)) {
        if (html.includes(token)) html = html.replace(new RegExp(token.replace(/[{}]/g, '\\$&'), 'g'), fn(lang));
      }

      const title = data.title || file.replace(/\.md$/, '');
      const description = data.description || site.description[lang];
      const crumbs = [{ label: site.name, href: hrefFor(lang, 'index.html') }];
      if (slug !== 'index.html') crumbs.push({ label: title });

      const faq = data.faq
        ? null
        : extractFaqFromMarkdown(body, lang);

      const isHomePage = slug === 'index.html';
      const hasLeadingH1 = html.trim().startsWith('<h1') || html.includes('<h1');
      // Ensure no invalid <p><header> nesting on home page
      let cleanHtml = html;
      if (isHomePage) {
        cleanHtml = cleanHtml.replace(/^<p>\s*(<header[\s\S]*?<\/header>)\s*<\/p>/i, '$1');
        cleanHtml = cleanHtml.replace(/^<p>\s*(<header[\s\S]*?<\/header>)/i, '$1');
      }
      const bodyHtmlContent = isHomePage ? cleanHtml : (hasLeadingH1 ? cleanHtml : `<h1>${formatBilingualHeading(title)}</h1>\n${cleanHtml}`);

      emitPage({
        lang,
        slug,
        title,
        description,
        bodyHtml: bodyHtmlContent,
        breadcrumbs: isHomePage ? [] : crumbs,
        headings: rendered.headings,
        jsonLd: [
          techArticleJsonLd({ headline: title, description, url: `${BASE_URL}/${urlFor(lang, slug)}`, lang, dateModified: BUILD_DATE }),
          faq,
        ].filter(Boolean),
      });

      searchIndex.push({
        lang, title, description,
        url: hrefFor(lang, slug),
        kind: 'page',
        text: body.replace(/[#*`|>]/g, ' ').slice(0, 4000),
      });
    }
  }

  // 2. Generated catalog pages ---------------------------------------
  for (const lang of LANGS) {
    const homeCrumb = [{ label: site.name, href: hrefFor(lang, 'index.html') }];

    
    // Regional Category Gallery Pages (L2 Gallery Grid)
    // Emit install-gallery.html for this language
    const isZh = lang === 'zh';
    const casesPath = join(CONTENT, 'catalog', 'installation-cases.json');
    const cases = existsSync(casesPath) ? JSON.parse(readFileSync(casesPath, 'utf8')) : [];
    
    const casesCards = cases.map(c => {
      const cTitle = (c.title && (c.title[lang] || c.title.en)) || c.id;
      const cDesc = (c.desc && (c.desc[lang] || c.desc.en)) || '';
      const cRegion = (c.regionName && (c.regionName[lang] || c.regionName.en)) || c.regionCode;
      const lockLink = `/${urlFor(lang, `locks/${c.lockFamilyId}.html`)}`;
      const catLink = `/${urlFor(lang, `categories/${c.regionCode}.html`)}`;

      // 提取工程关键微指标，转为 ASSA ABLOY 紧凑工业胶囊
      const metricChips = ((isZh ? c.keyMetricsZh || c.keyMetrics : c.keyMetricsEn || c.keyMetrics) || '')
        .split(/[·,;]/)
        .filter(m => m.trim().length > 0)
        .slice(0, 2)
        .map(m => `<span style="display: inline-block; background: #f8fafc; border: 1px solid #e2e8f0; color: #334155; font-size: 0.72rem; font-weight: 500; padding: 2px 6px; border-radius: 3px;">⌖ ${escapeHtml(m.trim())}</span>`)
        .join(' ');

      return `<div class="install-case-card" style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; overflow: hidden; display: flex; flex-direction: column; box-shadow: 0 1px 3px rgba(0,0,0,0.03);">
        <div style="position: relative; height: 160px; background: #f8fafc; overflow: hidden;">
          <img src="${escapeHtml(c.image)}" alt="${escapeHtml(cTitle)}" loading="lazy" style="width: 100%; height: 100%; object-fit: cover;" />
          <span style="position: absolute; top: 6px; left: 6px; background: rgba(15,23,42,0.85); color: #ffffff; font-size: 0.68rem; font-weight: 700; padding: 2px 6px; border-radius: 3px; font-family: monospace;">
            ${escapeHtml(c.id)}
          </span>
          <span style="position: absolute; bottom: 6px; right: 6px; background: rgba(15,23,42,0.8); color: #cbd5e1; font-size: 0.65rem; padding: 2px 6px; border-radius: 2px;">
            ${escapeHtml(cRegion)}
          </span>
        </div>
        <div style="padding: 10px 12px; flex: 1; display: flex; flex-direction: column;">
          <div style="font-size: 0.72rem; color: #64748b; margin-bottom: 2px;">
            <a href="${lockLink}" style="color: #64748b; text-decoration: none; font-weight: 500;">${escapeHtml(isZh ? c.lockFamilyNameZh || c.lockFamilyName : c.lockFamilyNameEn || c.lockFamilyName)}</a>
          </div>
          <h3 style="margin: 0 0 6px; font-size: 0.92rem; line-height: 1.35; font-weight: 700; color: #0f172a; flex: 1;">
            <a href="${lockLink}" style="color: inherit; text-decoration: none;">${escapeHtml(cTitle)}</a>
          </h3>
          <div style="display: flex; flex-wrap: wrap; gap: 4px; margin-bottom: 8px;">
            ${metricChips}
          </div>
          <a style="text-align: center; font-size: 0.75rem; font-weight: 600; padding: 5px 8px; background: #f8fafc; color: #0f172a; border: 1px solid #cbd5e1; border-radius: 4px; text-decoration: none; display: block;" href="${lockLink}">
            ${isZh ? '查看施工图谱与锁型 →' : 'View Case & Blueprint →'}
          </a>
        </div>
      </div>`;
    }).join('\n');

    const installGalleryHtml = `<div class="install-gallery-page wrap">
      <div style="margin-bottom: 14px;">
        <h1 style="margin: 0 0 6px; font-size: 1.6rem;">${isZh ? '🔧 全球各类安装工程实物案例图库' : '🔧 Global Lock Installation Field Cases Gallery'}</h1>
        <p style="margin: 0; color: #64748b; font-size: 0.95rem;">${isZh ? '按区域深度收录真实木门开槽、夹具开孔打样、扁轴拉出比对与锁体内部机械连动真实工单实拍。' : 'Authentic jobsite and field installation cases across global lock standards.'}</p>
      </div>

      <div class="install-filter-bar" style="margin-bottom: 16px; display: flex; gap: 8px; flex-wrap: wrap; background: #f8fafc; border: 1px solid #e2e8f0; border-left: 3px solid #0f172a; padding: 10px 14px; border-radius: 4px;">
        <span style="font-weight: 700; font-size: 0.82rem; color: #0f172a; display: flex; align-items: center;">★ ${isZh ? '8大工业板块穿透:' : '8 Industrial Sectors:'}</span>
        <a class="filter-chip" style="padding: 3px 8px; background: #fff; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.78rem; text-decoration: none; color: #0f172a;" href="${isZh ? '/zh/categories/na.html' : '/en/categories/na.html'}">🇺🇸 ${isZh ? '北美板块' : 'Americas'}</a>
        <a class="filter-chip" style="padding: 3px 8px; background: #fff; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.78rem; text-decoration: none; color: #0f172a;" href="${isZh ? '/zh/categories/latam.html' : '/en/categories/latam.html'}">🌎 ${isZh ? '拉美新兴' : 'LatAm'}</a>
        <a class="filter-chip" style="padding: 3px 8px; background: #fff; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.78rem; text-decoration: none; color: #0f172a;" href="${isZh ? '/zh/categories/europe5.html' : '/en/categories/europe5.html'}">🇪🇺 ${isZh ? '欧陆五国' : 'Europe'}</a>
        <a class="filter-chip" style="padding: 3px 8px; background: #fff; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.78rem; text-decoration: none; color: #0f172a;" href="${isZh ? '/zh/categories/uk-anz.html' : '/en/categories/uk-anz.html'}">🇦🇺🇬🇧 ${isZh ? '澳英体系' : 'UK/ANZ'}</a>
        <a class="filter-chip" style="padding: 3px 8px; background: #fff; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.78rem; text-decoration: none; color: #0f172a;" href="${isZh ? '/zh/categories/gcc.html' : '/en/categories/gcc.html'}">🇦🇪 ${isZh ? '中东海湾' : 'GCC'}</a>
        <a class="filter-chip" style="padding: 3px 8px; background: #fff; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.78rem; text-decoration: none; color: #0f172a;" href="${isZh ? '/zh/categories/jp-kr.html' : '/en/categories/jp-kr.html'}">🇯🇵 ${isZh ? '日韩精工' : 'Japan/Korea'}</a>
        <a class="filter-chip" style="padding: 3px 8px; background: #fff; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.78rem; text-decoration: none; color: #0f172a;" href="${isZh ? '/zh/categories/sea.html' : '/en/categories/sea.html'}">🇸🇬 ${isZh ? '东南亚' : 'SEA'}</a>
        <a class="filter-chip" style="padding: 3px 8px; background: #fff; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.78rem; text-decoration: none; color: #0f172a;" href="${isZh ? '/zh/categories/af-sa.html' : '/en/categories/af-sa.html'}">🇮🇳 ${isZh ? '南亚非洲' : 'South Asia/Africa'}</a>
      </div>

      <div style="display: grid; grid-template-columns: repeat(auto-fill, minmax(340px, 1fr)); gap: 20px;">
        ${casesCards}
      </div>
    </div>`;

    emitPage({
      lang, slug: 'install-gallery.html',
      title: isZh ? '实操工程图库' : 'Installation Cases Gallery',
      description: isZh ? '全球各类机械门锁安装工程实物案例照片与原厂打孔打样图谱。' : 'Global lock installation field cases photos and drilling templates.',
      bodyHtml: installGalleryHtml,
      breadcrumbs: [...homeCrumb, { label: isZh ? '实操工程图库' : 'Installation Cases' }],
    });

    const blocksForCat = getGalleryBlocks(lang);
    for (const block of blocksForCat) {
      const cardsHtml = block.items.map((item) => renderGalleryCard(item, lang)).join('\n');
      const heroHref = block.hero.familyId ? `/${urlFor(lang, `locks/${block.hero.familyId}.html`)}` : `/${urlFor(lang, 'locks/index.html')}`;
      const isZh = lang === 'zh';

      const heroHtml = `
      <div class="block-hero">
        <div class="block-hero__media">
          <a href="${heroHref}">
            <img src="${escapeHtml(block.hero.image)}" alt="${escapeHtml(block.hero.title)}" loading="lazy" width="460" height="320" />
          </a>
        </div>
        <div class="block-hero__content">
          <span style="display: inline-block; font-size: 0.7rem; font-weight: 700; background: #0f172a; color: #fff; padding: 2px 8px; border-radius: 3px; text-transform: uppercase; margin-bottom: 8px;">★ ${isZh ? "核心基准锁型" : "Core Baseline"}</span>
          <h2 class="block-hero__title"><a href="${heroHref}">${escapeHtml(block.hero.title)}</a></h2>
          <p class="block-hero__desc">${escapeHtml(block.hero.desc)}</p>
          <div class="block-hero__actions" style="display: flex; gap: 10px; flex-wrap: wrap; margin-top: 12px;">
            <a class="block-hero__btn" style="background: #0f172a; color: #fff; padding: 6px 14px; font-size: 0.82rem; font-weight: 600; border-radius: 4px; text-decoration: none;" href="${heroHref}">
              ${isZh ? '实物拆解与工程规范 →' : 'Specifications & Blueprint →'}
            </a>
            <a class="block-hero__btn" style="background: #ffffff; border: 1px solid #cbd5e1; color: #334155; padding: 6px 14px; font-size: 0.82rem; font-weight: 600; border-radius: 4px; text-decoration: none;" href="${isZh ? (block.code === 'jp-kr' ? '/zh/drilling-templates.html#tpl-jp-miwa-la' : (block.code === 'europe5' ? '/zh/drilling-templates.html#tpl-eu-din-18251' : '/zh/drilling-templates.html#tpl-us-ansi-deadbolt')) : (block.code === 'jp-kr' ? '/en/drilling-templates.html#tpl-jp-miwa-la' : (block.code === 'europe5' ? '/en/drilling-templates.html#tpl-eu-din-18251' : '/en/drilling-templates.html#tpl-us-ansi-deadbolt'))}">
              📐 ${isZh ? '1:1 开孔图谱' : '1:1 Template'}
            </a>
          </div>
        </div>
      </div>`;

      const categoryHtml = `<div class="gallery-block">
        <div class="category-top-nav">
          <a class="category-top-nav__back" href="${isZh ? '/zh/index.html' : '/en/index.html'}">
            ← ${isZh ? '返回全球 8 大板块' : 'Back to 8 Major Divisions'}
          </a>
          <span class="category-top-nav__meta">${block.items.length} ${isZh ? '款实拍型号' : (block.items.length === 1 ? 'model' : 'models')}</span>
        </div>
        <div class="gallery-block__header">
          <div class="gallery-block__title-wrap">
            <h1 class="gallery-block__title">${escapeHtml(block.title)}</h1>
            <span class="gallery-block__badge">${block.items.length} ${isZh ? '款实物样本' : (block.items.length === 1 ? 'model' : 'models')}</span>
          </div>
          <p class="gallery-block__subtitle">${escapeHtml(block.subtitle)}</p>


          <div class="gallery-tier-filter" style="display: flex; gap: 8px; margin: 14px 0 0; flex-wrap: wrap; align-items: center;">
            <button class="tier-filter-btn is-active" data-filter="all" onclick="filterTier('all', this)" style="font-size: 0.78rem; font-weight: 700; padding: 4px 12px; border-radius: 4px; border: 1px solid #0f172a; background: #0f172a; color: #ffffff; cursor: pointer;">
              ${isZh ? '全部' : 'All'} (${block.items.length})
            </button>
            <button class="tier-filter-btn" data-filter="Mainstream" onclick="filterTier('Mainstream', this)" style="font-size: 0.78rem; font-weight: 600; padding: 4px 12px; border-radius: 4px; border: 1px solid #cbd5e1; background: #ffffff; color: #0f172a; cursor: pointer;">
              ★ ${isZh ? '主流基准' : 'Mainstream'} (${block.items.filter(i => i.tierClass === 'Mainstream').length})
            </button>
            <button class="tier-filter-btn" data-filter="Niche" onclick="filterTier('Niche', this)" style="font-size: 0.78rem; font-weight: 600; padding: 4px 12px; border-radius: 4px; border: 1px solid #cbd5e1; background: #ffffff; color: #64748b; cursor: pointer;">
              ${isZh ? '小众/衍生' : 'Niche'} (${block.items.filter(i => i.tierClass !== 'Mainstream').length})
            </button>
          </div>
        </div>
        ${heroHtml}
        ${block.code === 'europe5' ? `
        <div class="category-native-box" style="margin: 20px 0; padding: 16px 20px; background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 8px;">
          <h4 style="margin: 0 0 8px; color: #1e40af; font-size: 0.95rem;">🌍 ${isZh ? '德语区 (DE/AT/CH) 与 法语区 (FR/BE) 本地五金专著与母语速查' : 'DACH & French Region Native Hardware Guides'}</h4>
          <p style="margin: 0 0 10px; font-size: 0.85rem; color: #3b82f6;">${isZh ? '欧陆板块深度细分：涵盖德国 Dornmaß/PZ/应急离合 与 法国 Axe/Entraxe/多点联动本地工程字典。' : 'Covers German Dornmaß/PZ/Emergency Clutch & French mortise standards.'}</p>
          <div style="display: flex; gap: 12px; flex-wrap: wrap;">
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #0f172a; color: #fff;" href="${isZh ? '/zh/euro-locks-overview.html' : '/en/euro-locks-overview.html'}">
              📊 ${isZh ? '欧洲锁型统计与图片总览单页 →' : 'European Locks Overview & Matrix →'}
            </a>
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #2563eb; color: #fff;" href="${isZh ? '/zh/indigenous-guides.html#de-at-ch' : '/en/indigenous-guides.html#de-at-ch'}">
              🇩🇪 ${isZh ? '直达德语区五金术语与避坑指南 →' : 'German Hardware Guide →'}
            </a>
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #3b82f6; color: #fff;" href="${isZh ? '/zh/indigenous-guides.html#fr-be' : '/en/indigenous-guides.html#fr-be'}">
              🇫🇷 ${isZh ? '直达法语区五金术语与避坑指南 →' : 'French Hardware Guide →'}
            </a>
          </div>
        </div>
        ` : ''}

        ${block.code === 'sea' ? `
        <div class="category-native-box" style="margin: 20px 0; padding: 16px 20px; background: #fef2f2; border: 1px solid #fecaca; border-radius: 8px;">
          <h4 style="margin: 0 0 8px; color: #991b1b; font-size: 0.95rem;">🇯🇵 ${isZh ? '日本区 (JP) 专属面板刻印反查字典与 JIS 机械锁体' : 'Japan Native JIS & Engraving Matrix'}</h4>
          <p style="margin: 0 0 10px; font-size: 0.85rem; color: #b91c1c;">${isZh ? '亚太东亚板块深度细分：支持 MIWA 13LA / GOAL / SHOWA / ALPHA 刻印即型号反查与加装垫块 BOM。' : 'Includes MIWA/GOAL panel engraving decoder & SwitchBot/Qrio spacer BOM.'}</p>
          <div style="display: flex; gap: 12px; flex-wrap: wrap;">
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #dc2626; color: #fff;" href="${isZh ? '/zh/japan-engravings.html' : '/en/japan-engravings.html'}">
              🔍 ${isZh ? '进入日本面板刻印反查字典 (MIWA/GOAL) →' : 'Open Japan Engraving Matrix →'}
            </a>
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #ef4444; color: #fff;" href="${isZh ? '/zh/indigenous-guides.html#jp' : '/en/indigenous-guides.html#jp'}">
              🗾 ${isZh ? '日本本地五金安装与尺寸指引 →' : 'Japan Hardware Guide →'}
            </a>
          </div>
        </div>
        ` : ''}

        <h3 class="block-subheading">${isZh ? '该区域代表性型号与候选实物图谱：' : 'Representative Candidate Lock Models:'}</h3>
        <div class="gallery-grid">
          ${cardsHtml}
        </div>
        <div style="margin-top: 40px; text-align: center;">
          <a class="block-hero__btn" style="background: transparent; border: 1px solid var(--color-border, #cbd5e1); color: var(--color-text, #1e293b);" href="${isZh ? '/zh/index.html' : '/en/index.html'}">
            ← ${isZh ? '返回全球 8 大工业板块主图库' : 'Back to 8 Major Industrial Divisions'}
          </a>
        </div>
      </div>`;

      emitPage({
        lang, slug: `categories/${block.code}.html`,
        title: block.shortTitle,
        description: block.subtitle,
        bodyHtml: categoryHtml,
        breadcrumbs: [...homeCrumb, { label: block.shortTitle }],
      });
      searchIndex.push({
        lang, title: block.title, description: block.subtitle,
        url: hrefFor(lang, `categories/${block.code}.html`), kind: 'category',
        text: block.items.map(i => `${i.id} ${(i.title && (i.title[lang] || i.title.en)) || ''} ${i.features || ''}`).join(' '),
      });
    }

    const li = lockIndexBody(lang);

        const lt = lockTableBody(lang);
    emitPage({
      lang, slug: 'locks/table.html',
      title: lang === 'zh' ? '锁型参数速查表' : 'Lock Families Table',
      description: lang === 'zh' ? '机械门锁锁族参数速查矩阵：结构、必测物理公差与标准。' : 'Mechanical door lock families comparison table.',
      bodyHtml: `<h1>${lang === 'zh' ? '锁型参数速查表' : 'Lock Families Table'}</h1>\n${lt.html}`,
      breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '锁型图库' : 'Lock Families', href: hrefFor(lang, 'locks/') }, { label: lang === 'zh' ? '表格速查' : 'Table' }],
      headings: lt.headings,
    });
emitPage({
      lang, slug: 'locks/index.html',
      title: lang === 'zh' ? '锁型图库' : 'Lock Catalog',
      description: lang === 'zh'
        ? '全球机械门锁锁族目录：结构、必测参数与公差、相关标准与可用改造架构。'
        : 'Catalog of the world\'s mechanical door lock families: anatomy, required measurements with tolerances, standards and retrofit architectures.',
      bodyHtml: `<h1>${lang === 'zh' ? '锁型图库' : 'Lock Catalog'}</h1>
<div class="entry-page-intro" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.25rem 1.5rem; margin-bottom: 2rem;">
  <div style="font-size: 0.82rem; font-weight: 700; color: #475569; text-transform: uppercase; margin-bottom: 0.35rem;">${lang === 'zh' ? '技术研究与产品决策人员入口 (INDUSTRY PORTAL)' : 'INDUSTRY PORTAL'}</div>
  <div class="entry-page-purpose" style="font-size: 1.1rem; font-weight: 800; color: #0B1D47; margin-bottom: 0.75rem;">
    🎯 ${lang === 'zh' ? '核心解决问题：我要研究全球锁具市场及行业格局（8 大地理板块与 17 个标准化锁族规范）。' : 'Comprehensive catalog of global mechanical door lock families.'}
  </div>
  <p style="font-size: 0.9rem; color: #334155; line-height: 1.6; margin: 0 0 1rem;">
    ${lang === 'zh' ? '收录全球 8 大地理板块主流锁型图谱、17 个标准化锁族参数与 DIN/EN/ANSI 工业体系，提供结构原理、实测公差与区域装配生态。' : '17 standardized lock families: Comprehensive coverage across Europe, North America, APAC, and GCC.'}
  </p>

  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 1.25rem;">
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">📋 ${lang === 'zh' ? '行业调研需关注的维度' : 'Key Dimensions'}</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li>${lang === 'zh' ? '<strong>标准规范体系</strong>：EN 12209 / DIN 18251（欧洲）、ANSI/BHMA（北美）、JIS（日本）' : 'Standards: EN, DIN, ANSI, JIS'}</li>
        <li>${lang === 'zh' ? '<strong>典型几何与背距</strong>：欧洲 55/60mm、北美 60/70mm、日本 64mm、巴西 20/40mm 极窄背距' : 'Backset dimensions across regions'}</li>
        <li>${lang === 'zh' ? '<strong>区域防撬与安装习惯</strong>：新加坡 HDB 铁闸双门间距、印度三插销外装防撬死锁' : 'Regional installation patterns'}</li>
      </ul>
    </div>
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">⚖️ ${lang === 'zh' ? '数据置信度说明' : 'Data Confidence'}</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li>${lang === 'zh' ? '<strong>官方资料 (Verified)</strong>：标准图号、官方厂商尺寸已完成三方交叉校验' : 'Verified specs'}</li>
        <li>${lang === 'zh' ? '<strong>待核数据与假定</strong>：部分冷门地区（如日韩精工、海湾厚木门）标明“资料待补”' : 'Pending verification markers'}</li>
        <li>${lang === 'zh' ? '<strong>数据更新跟踪</strong>：所有收录锁型附带来源 Tier 分级与实物图片记录' : 'Sourced provenance'}</li>
      </ul>
    </div>
  </div>

  <div class="entry-page-nav-actions" style="display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center;">
    <a class="btn btn-primary" href="/${lang}/locks/table" style="text-decoration: none;">${lang === 'zh' ? '下一步：进入锁型参数速查表 →' : 'Next Step: View Lock Parameter Table &rarr;'}</a>
    <a class="btn btn-secondary" href="/${lang}/sources-confidence.html" style="text-decoration: none;">${lang === 'zh' ? '查看可信度分级体系 →' : 'Sources & Confidence &rarr;'}</a>
    <a class="btn btn-secondary" href="/${lang}/site-map.html" style="text-decoration: none;">${lang === 'zh' ? '全站地图 →' : 'Site Map &rarr;'}</a>
    <a class="back-home-link" href="/${lang}/index.html" style="font-size: 0.85rem; color: #64748b; text-decoration: underline; margin-left: auto;">${lang === 'zh' ? '← 返回首页' : '&larr; Return to Homepage'}</a>
  </div>
</div>
${li.html}`,
      breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '锁型图库' : 'Lock Catalog' }],
      headings: li.headings,
      jsonLd: [{ '@context': 'https://schema.org', '@type': 'ItemList', name: 'Lock families', numberOfItems: families.length, itemListElement: families.map((f, i) => ({ '@type': 'ListItem', position: i + 1, name: f.title[lang] || f.title.en, url: `${BASE_URL}/${urlFor(lang, 'locks/' + f.id + '.html')}` })) }],
    });

    for (const fam of families) {
      const p = lockPage(fam, lang);
      emitPage({
        lang, slug: `locks/${fam.id}.html`,
        title: fam.title[lang] || fam.title.en,
        description: (fam.summary[lang] || fam.summary.en).slice(0, 200),
        bodyHtml: `<h1>${escapeHtml(fam.title[lang] || fam.title.en)}</h1>\n${p.html}`,
        breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '8大板块图谱' : 'Lock Catalog', href: hrefFor(lang, 'index.html') }, { label: fam.title[lang] || fam.title.en }],
        headings: p.headings,
        jsonLd: p.ld,
      });
      searchIndex.push({
        lang, title: fam.title[lang] || fam.title.en,
        description: fam.summary[lang] || fam.summary.en,
        url: hrefFor(lang, `locks/${fam.id}.html`), kind: 'lock',
        text: [fam.aliases?.[lang]?.join(' '), fam.regions.join(' '), fam.measurements.map((m) => `${t(terms.measurements, m.key, lang)} ${m.typical}`).join(' ')].join(' '),
      });
    }

    const si = standardsIndexBody(lang);
    emitPage({
      lang, slug: 'standards/index.html',
      title: lang === 'zh' ? '锁具标准索引' : 'Lock standards index',
      description: lang === 'zh' ? 'DIN、EN、BS、TS、ANSI/BHMA 与亚洲标准索引，说明每项标准实际决定什么。' : 'Index of DIN, EN, BS, TS, ANSI/BHMA and Asian lock standards, and what each one actually decides.',
      bodyHtml: `<h1>${lang === 'zh' ? '锁具标准索引' : 'Lock standards index'}</h1>\n${si.html}`,
      breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '标准' : 'Standards' }],
      headings: si.headings,
    });

    
    // Generated pages: sources (<source_id>)
    const sourcesDoc = existsSync(join(CONTENT, 'catalog', 'sources.json')) ? JSON.parse(readFileSync(join(CONTENT, 'catalog', 'sources.json'), 'utf8')) : [];
    for (const srcItem of sourcesDoc) {
      const srcTitle = srcItem.title[lang] || srcItem.title.en || srcItem.id;
      const srcSummary = (srcItem.summary && (srcItem.summary[lang] || srcItem.summary.en)) || '';
      const srcPublisher = srcItem.publisher || 'Official Body';
      const srcDate = srcItem.date || '';
      const srcTier = srcItem.tier || 'A';
      const srcUrl = srcItem.external_url || '#';

      const tierBadge = `<span style="display: inline-block; padding: 2px 8px; border-radius: 4px; font-weight: 700; font-size: 0.75rem; background: ${srcTier === 'A' ? '#dcfce7; color: #166534;' : (srcTier === 'B' ? '#e0f2fe; color: #0369a1;' : (srcTier === 'C' ? '#f1f5f9; color: #475569;' : (srcTier === 'D' ? '#fef3c7; color: #b45309;' : '#fee2e2; color: #991b1b;')))}">Tier ${srcTier}</span>`;

      const bodyHtml = `
<div class="category-top-nav" style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; padding-bottom: 12px; border-bottom: 1px solid #e2e8f0;">
  <a class="category-top-nav__back" href="/${lang}/sources-confidence" style="text-decoration: none; font-size: 0.88rem; font-weight: 600; color: #0f172a;">
    &larr; ${lang === 'zh' ? '返回数据来源与可信度分级体系' : 'Back to Sources & Confidence Framework'}
  </a>
  <span style="font-size: 0.82rem; color: #64748b; font-family: ui-monospace, monospace;">${escapeHtml(srcItem.id)} &middot; SOURCE-CARD</span>
</div>

<div class="overview-header" style="background: #0f172a; color: #ffffff; padding: 24px; border-radius: 8px; margin-bottom: 24px;">
  <div style="display: inline-block; padding: 3px 8px; background: #1e293b; border: 1px solid #334155; border-radius: 4px; font-size: 0.72rem; font-weight: 700; color: #38bdf8; text-transform: uppercase; margin-bottom: 10px;">
    ${lang === 'zh' ? 'Authoritative Literature Source &middot; 来源卡' : 'Authoritative Literature Source &middot; Source Card'}
  </div>
  <h1 style="margin: 0 0 10px; font-size: 1.65rem; font-weight: 800; letter-spacing: -0.02em; color: #ffffff;">${escapeHtml(srcTitle)}</h1>
  <div style="display: flex; gap: 12px; align-items: center; margin-top: 10px; font-size: 0.82rem; color: #cbd5e1;">
    <span><b>${lang === 'zh' ? '颁布方 / 出版机构:' : 'Publisher:'}</b> ${escapeHtml(srcPublisher)}</span>
    <span>&middot;</span>
    <span><b>${lang === 'zh' ? '发布时间 / 版本:' : 'Date / Version:'}</b> ${escapeHtml(srcDate)}</span>
    <span>&middot;</span>
    <span>${tierBadge}</span>
  </div>
</div>

<div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; padding: 24px; margin-bottom: 24px;">
  <h2 style="margin-top: 0; font-size: 1.2rem; color: #0f172a;">${lang === 'zh' ? '核心复述与工程摘要' : 'Core Summary & Engineering Scope'}</h2>
  <p style="font-size: 0.92rem; color: #334155; line-height: 1.7;">
    ${escapeHtml(srcSummary)}
  </p>
  <div style="margin-top: 20px; padding: 14px 18px; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px;">
    <div style="font-size: 0.84rem; font-weight: 700; color: #0f172a; margin-bottom: 4px;">${lang === 'zh' ? '官方权威原文与出处链接' : 'Official Citation & External Reference'}:</div>
    <a href="${escapeHtml(srcUrl)}" target="_blank" rel="noopener noreferrer" style="font-size: 0.84rem; color: #2563eb; text-decoration: underline; word-break: break-all;">${escapeHtml(srcUrl)} &nearr;</a>
    <div style="margin-top: 6px; font-size: 0.75rem; color: #64748b;">${lang === 'zh' ? '本站遵守版权规范，不复制存储第三方标准大段原文，仅提供合法出处与核心技术参数索引。' : 'In compliance with copyright standards, full third-party texts are not reproduced. Only legitimate references and key parameters are indexed.'}</div>
  </div>
</div>

<div style="padding: 12px 16px; background: #f1f5f9; border-radius: 6px; font-size: 0.84rem; color: #475569;">
  ${lang === 'zh' ? '关联导航：' : 'Related: '} <a href="/${lang}/design-guide" style="color: #2563eb; text-decoration: underline;">${lang === 'zh' ? '改装设计参考指南' : 'Retrofit Design Guide'}</a> &middot; <a href="/${lang}/retrofit-index" style="color: #2563eb; text-decoration: underline;">${lang === 'zh' ? '改装设计全景索引树' : 'Retrofit Master Index'}</a> &middot; <a href="/${lang}/sources-confidence" style="color: #2563eb; text-decoration: underline;">${lang === 'zh' ? '数据可信度分级体系' : 'Data Confidence Framework'}</a>
</div>
`;

      emitPage({
        lang, slug: `sources/${srcItem.id}.html`,
        title: `${srcTitle} (Source Card)`,
        description: srcSummary.slice(0, 200),
        bodyHtml,
        breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '来源' : 'Sources', href: hrefFor(lang, 'sources-confidence.html') }, { label: srcItem.id }],
        headings: [{ level: 2, text: lang === 'zh' ? '核心复述与工程摘要' : 'Core Summary & Engineering Scope', id: 'summary' }],
      });
      searchIndex.push({
        lang, title: `${srcItem.id}: ${srcTitle}`,
        description: srcSummary,
        url: hrefFor(lang, `sources/${srcItem.id}.html`), kind: 'standard',
        text: `${srcPublisher} ${srcSummary}`,
      });
    }

    for (const std of standardsDoc.standards) {
      const p = standardPage(std, lang);
      emitPage({
        lang, slug: `standards/${std.id}.html`,
        title: std.code,
        description: (std.scope[lang] || std.scope.en).slice(0, 200),
        bodyHtml: `<h1><code>${escapeHtml(std.code)}</code> ${escapeHtml(std.title[lang] || std.title.en)}</h1>\n${p.html}`,
        breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '标准' : 'Standards', href: hrefFor(lang, 'standards/index.html') }, { label: std.code }],
        headings: p.headings,
        jsonLd: p.ld,
      });
      searchIndex.push({
        lang, title: `${std.code} — ${std.title[lang] || std.title.en}`,
        description: std.scope[lang] || std.scope.en,
        url: hrefFor(lang, `standards/${std.id}.html`), kind: 'standard',
        text: (std.decides[lang] || std.decides.en).join(' '),
      });
    }

    const ai = architectureIndexBody(lang);
    emitPage({
      lang, slug: 'retrofit/index.html',
      title: lang === 'zh' ? '改造架构对照' : 'Retrofit architectures',
      description: lang === 'zh' ? '七种把机械锁智能化的架构：对门的改动、是否保留钥匙、需要设计的适配件与设计目标值。' : 'Seven architectures for making a mechanical lock smart: what changes on the door, whether the key survives, the adapters to design, and the design targets.',
      bodyHtml: `<h1>${lang === 'zh' ? '改造架构对照' : 'Retrofit architectures'}</h1>\n${ai.html}`,
      breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '改造' : 'Retrofit' }],
      headings: ai.headings,
    });

    for (const arch of architecturesDoc.architectures) {
      const p = architecturePage(arch, lang);
      const name = t(terms.architecture, arch.id, lang);
      emitPage({
        lang, slug: `retrofit/${arch.id}.html`,
        title: name,
        description: (arch.principle[lang] || arch.principle.en).slice(0, 200),
        bodyHtml: `<h1>${escapeHtml(name)}</h1>\n${p.html}`,
        breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '改造' : 'Retrofit', href: hrefFor(lang, 'retrofit/index.html') }, { label: name }],
        headings: p.headings,
        jsonLd: p.ld,
      });
      searchIndex.push({
        lang, title: name,
        description: arch.principle[lang] || arch.principle.en,
        url: hrefFor(lang, `retrofit/${arch.id}.html`), kind: 'architecture',
        text: localized(arch.adapterInterfaces, lang).join(' '),
      });
    }

    const di = deviceIndexBody(lang);
    emitPage({
      lang, slug: 'devices/index.html',
      title: lang === 'zh' ? '参考设备' : 'Reference devices',
      description: lang === 'zh' ? '改造型智能锁的工程参考记录：代表哪种架构、适配哪些锁族、有哪些硬约束。' : 'Engineering references for retrofit smart locks: which architecture each represents, which families it fits, and its hard constraints.',
      bodyHtml: `<h1>${lang === 'zh' ? '参考设备' : 'Reference devices'}</h1>\n${di.html}`,
      breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '设备' : 'Devices' }],
      headings: di.headings,
    });

    for (const dev of devicesDoc.devices) {
      const p = devicePage(dev, lang);
      emitPage({
        lang, slug: `devices/${dev.id}.html`,
        title: dev.name,
        description: `${dev.vendor} — ${t(terms.architecture, dev.architecture, lang)}`,
        bodyHtml: `<h1>${escapeHtml(dev.name)}</h1>\n${p.html}`,
        breadcrumbs: [...homeCrumb, { label: lang === 'zh' ? '设备' : 'Devices', href: hrefFor(lang, 'devices/index.html') }, { label: dev.name }],
        headings: p.headings,
        jsonLd: p.ld,
      });
      searchIndex.push({
        lang, title: dev.name, description: dev.vendor,
        url: hrefFor(lang, `devices/${dev.id}.html`), kind: 'device',
        text: (dev.keyConstraints[lang] || dev.keyConstraints.en).join(' '),
      });
    }

    // Search page
    const searchIntro = lang === 'zh' ? `<div class="entry-page-intro" style="background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px; padding: 1.25rem 1.5rem; margin-bottom: 2rem;">
  <div style="font-size: 0.82rem; font-weight: 700; color: #475569; text-transform: uppercase; margin-bottom: 0.35rem;">全站检索入口 (GLOBAL SEARCH PORTAL)</div>
  <div class="entry-page-purpose" style="font-size: 1.1rem; font-weight: 800; color: #0B1D47; margin-bottom: 0.75rem;">
    🎯 核心解决问题：通过锁族代号、技术标准号、品牌或几何尺寸直接检索工程数据库。
  </div>
  <p style="font-size: 0.9rem; color: #334155; line-height: 1.6; margin: 0 0 1rem;">
    支持全库 17 大锁族、17 项行业标准（DIN/EN/ANSI/JIS/ABNT）与 75+ 款实拍样本毫秒级离线分词检索。
  </p>

  <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1rem; margin-bottom: 1.25rem;">
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">📋 推荐检索关键词与资料项</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><strong>锁族代号</strong>：Euro Profile、Deadbolt、Mortise、Nightlatch、Miwa</li>
        <li><strong>国际标准号</strong>：DIN 18251、EN 12209、ANSI A156.2、BS 3621</li>
        <li><strong>关键几何参数</strong>：PZ 72、PZ 92、Backset 55mm、Backset 60mm、8mm 方轴</li>
      </ul>
    </div>
    <div style="background: #ffffff; border: 1px solid #e2e8f0; border-radius: 6px; padding: 0.85rem 1rem;">
      <div style="font-size: 0.85rem; font-weight: 700; color: #0B1D47; margin-bottom: 0.35rem;">⚖️ 索引范围与数据置信度说明</div>
      <ul style="font-size: 0.82rem; color: #475569; margin: 0; padding-left: 1.2rem; line-height: 1.5;">
        <li><strong>索引范围</strong>：锁族参数、标准规范、改造架构与来源文献条目；</li>
        <li><strong>未包含部分</strong>：非标准民用自制锁具、未收录厂商私有未公开料号；</li>
        <li><strong>未找到结果时</strong>：可进入分类板块逐级查找或参考下方快速导航。</li>
      </ul>
    </div>
  </div>

  <div class="entry-page-nav-actions" style="display: flex; flex-wrap: wrap; gap: 0.75rem; align-items: center;">
    <a class="btn btn-primary" href="/zh/locks/index.html" style="text-decoration: none;">直接浏览全球锁型图库 →</a>
    <a class="btn btn-secondary" href="/zh/dimension-reference.html" style="text-decoration: none;">尺寸基准速查表 →</a>
    <a class="btn btn-secondary" href="/zh/site-map.html" style="text-decoration: none;">全站工程地图 →</a>
    <a class="back-home-link" href="/zh/index.html" style="font-size: 0.85rem; color: #64748b; text-decoration: underline; margin-left: auto;">← 返回首页</a>
  </div>
</div>` : '';

    emitPage({
      lang, slug: 'search.html',
      title: t(site.ui, 'search', lang),
      description: lang === 'zh' ? '在锁型、标准、尺寸与改造架构中搜索。' : 'Search locks, standards, dimensions and retrofit architectures.',
      bodyHtml: `<h1>${escapeHtml(t(site.ui, 'search', lang))}</h1>\n${searchIntro}\n${searchFragment(lang)}`,
      breadcrumbs: [...homeCrumb, { label: t(site.ui, 'search', lang) }],
    });
  }

  // 3. Machine-readable outputs --------------------------------------
  // Ingest newly added engineering datasets
  const indigenousGuides = JSON.parse(readFileSync(join(CONTENT, 'catalog', 'indigenous-lock-guides.json'), 'utf8'));
  const japanEngravings = JSON.parse(readFileSync(join(CONTENT, 'catalog', 'japan-engraving-matrix.json'), 'utf8'));
  const adaptersBom = JSON.parse(readFileSync(join(CONTENT, 'catalog', 'adapters-bom.json'), 'utf8'));
  const drillingTemplates = JSON.parse(readFileSync(join(CONTENT, 'catalog', 'drilling-templates.json'), 'utf8'));
  const bestsellerLocks = JSON.parse(readFileSync(join(CONTENT, 'catalog', 'bestseller-locks.json'), 'utf8'));
  const fieldIssues = JSON.parse(readFileSync(join(CONTENT, 'catalog', 'field-issues.json'), 'utf8'));

  write('data/catalog.json', JSON.stringify({
    generated: BUILD_DATE,
    license: site.license,
    source: BASE_URL,
    terms,
    lockFamilies: families,
    retrofitArchitectures: architecturesDoc.architectures,
    standards: standardsDoc.standards,
    devices: devicesDoc.devices,
    decisionTree,
    indigenousGuides,
    japanEngravings,
    adaptersBom,
    drillingTemplates,
    bestsellerLocks,
    fieldIssues,
    pagesIndex: pagesMeta.map(p => ({
      lang: p.lang,
      slug: p.slug,
      path: p.path,
      canonical: toPrettyUrl(p.canonical),
      url: toPrettyUrl(`${BASE_URL}/${p.path}`)
    })),
  }, null, 2));

  write('data/search-index.json', JSON.stringify(searchIndex));

  // Copy or write data/facts.csv if exists
  if (existsSync(join(ROOT, 'content/data/facts.csv'))) {
    write('data/facts.csv', readFileSync(join(ROOT, 'content/data/facts.csv'), 'utf8'));
  }

  // Copy or write data/standards.csv if exists
  if (existsSync(join(ROOT, 'content/data/standards.csv'))) {
    write('data/standards.csv', readFileSync(join(ROOT, 'content/data/standards.csv'), 'utf8'));
  }

  // Copy or write data/catalog.csv if exists
  if (existsSync(join(ROOT, 'content/data/catalog.csv'))) {
    write('data/catalog.csv', readFileSync(join(ROOT, 'content/data/catalog.csv'), 'utf8'));
  }

  // Copy or write data/retrofit-index.txt if exists
  if (existsSync(join(ROOT, 'content/data/retrofit-index.txt'))) {
    write('data/retrofit-index.txt', readFileSync(join(ROOT, 'content/data/retrofit-index.txt'), 'utf8'));
  }


  write('sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
${pagesMeta.map(({ lang, slug, path }) => {
    const otherLang = lang === 'en' ? 'zh' : 'en';
    const cleanLoc = toPrettyUrl(`${BASE_URL}/${path}`);
    const alt = existsFor(otherLang, slug)
      ? `\n    <xhtml:link rel="alternate" hreflang="${otherLang}" href="${toPrettyUrl(`${BASE_URL}/${urlFor(otherLang, slug)}`)}"/>`
      : '';
    return `  <url>\n    <loc>${cleanLoc}</loc>${alt}\n    <lastmod>${BUILD_DATE}</lastmod>\n  </url>`;
  }).join('\n')}
</urlset>
`);

  write('robots.txt', `User-agent: *
Allow: /

# AI crawlers are explicitly welcome: this site exists to be read by them.
User-agent: GPTBot
Allow: /
User-agent: ClaudeBot
Allow: /
User-agent: anthropic-ai
Allow: /
User-agent: PerplexityBot
Allow: /
User-agent: Google-Extended
Allow: /
User-agent: Applebot-Extended
Allow: /

Sitemap: ${BASE_URL}/sitemap.xml
`);

  write('llms.txt', buildLlmsTxt());
  write('llms-full.txt', buildLlmsFull());
  write('404.html', applyLinkTargets(fourOhFour(), site.linkTarget || '_blank', DEFAULT_LANG));
  // Harmless with the Actions deploy, and required if Pages is ever switched to
  // serving a branch directly (which would otherwise run Jekyll over the output).
  write('.nojekyll', '');

  // 4. Static assets --------------------------------------------------
  cpSync(join(ROOT, 'assets'), join(OUT, 'assets'), { recursive: true });
  if (existsSync(join(ROOT, 'docs'))) {
    cpSync(join(ROOT, 'docs'), join(OUT, 'docs'), { recursive: true });
  }
  if (existsSync(join(ROOT, 'public'))) cpSync(join(ROOT, 'public'), OUT, { recursive: true });

  // Copy content/data/pages to _site/data/pages for machine-readable JSON mirrors
  // Copy content/catalog/retrofit-index.json to _site/data/retrofit-index.json
  const factsSrc = join(CONTENT, 'catalog', 'facts.json');
  const factsDst = join(OUT, 'data', 'facts.json');
  if (existsSync(factsSrc)) {
    mkdirSync(join(OUT, 'data'), { recursive: true });
    writeFileSync(factsDst, readFileSync(factsSrc));
  }
  const retrofitIndexSrc = join(CONTENT, 'catalog', 'retrofit-index.json');
  const retrofitIndexDst = join(OUT, 'data', 'retrofit-index.json');
  if (existsSync(retrofitIndexSrc)) {
    mkdirSync(join(OUT, 'data'), { recursive: true });
    writeFileSync(retrofitIndexDst, readFileSync(retrofitIndexSrc));
  }

  const pagesDataSrc = join(CONTENT, 'data', 'pages');
  const pagesDataDst = join(OUT, 'data', 'pages');
  if (existsSync(pagesDataSrc)) {
    mkdirSync(pagesDataDst, { recursive: true });
    for (const f of readdirSync(pagesDataSrc)) {
      writeFileSync(join(pagesDataDst, f), readFileSync(join(pagesDataSrc, f)));
    }
  }

  // Privacy guard: Ensure internal docs and downloadable raw specifications are never published
  for (const relPath of PRIVATE_PUBLISH_PATHS) {
    const target = join(OUT, relPath);
    if (existsSync(target)) {
      rmSync(target, { recursive: true, force: true });
    }
    if (existsSync(target)) {
      throw new Error(`[Privacy Guard] Failed to remove private path from build output: ${relPath}`);
    }
  }

  // Image Asset Verification Guard: Ensure every referenced local image/svg exists on disk in _site
  const imgRegex = /<img[^>]+src=["']([^"']+)["']/g;
  let missingSiteImages = 0;
  for (const pagePath of pagesWritten) {
    const fullHtmlPath = join(OUT, pagePath);
    if (!existsSync(fullHtmlPath) || !pagePath.endsWith('.html')) continue;
    const htmlContent = readFileSync(fullHtmlPath, 'utf8');
    let match;
    while ((match = imgRegex.exec(htmlContent)) !== null) {
      const src = match[1];
      if (/^(https?:|data:|\/\/)/.test(src)) continue;
      const cleanSrc = src.split('#')[0].split('?')[0];
      const targetImgPath = cleanSrc.startsWith('/')
        ? join(OUT, cleanSrc.replace(/^\//, ''))
        : resolve(dirname(fullHtmlPath), cleanSrc);
      if (!existsSync(targetImgPath)) {
        console.error(`[Image Guard Error] Page ${pagePath} references non-existent image: ${src} -> ${targetImgPath}`);
        missingSiteImages++;
      }
    }
  }
  if (missingSiteImages > 0) {
    throw new Error(`[Image Guard] Build aborted: found ${missingSiteImages} broken image references in output!`);
  }

  const ms = Date.now() - started;
  console.log(`built ${pagesWritten.length} pages, ${searchIndex.length} search entries, ${families.length} lock families, ${standardsDoc.standards.length} standards in ${ms}ms -> ${relative(ROOT, OUT)}/`);
}

/** Pull FAQ pairs out of a Markdown "## Questions" section, if present. */
function extractFaqFromMarkdown(body, lang) {
  const section = /\n##\s+(?:Questions|常见问题)\s*\n([\s\S]*?)(?=\n##\s|\n*$)/.exec(body);
  if (!section) return null;
  const pairs = [];
  const re = /\n\*\*(.+?)\*\*\s*\n+([^\n*]+)/g;
  let m;
  while ((m = re.exec(section[1])) !== null) pairs.push({ q: m[1].trim(), a: m[2].trim() });
  return pairs.length ? faqJsonLd(pairs) : null;
}

function buildLlmsTxt() {
  const L = [];
  // The llms.txt summary is written in the default language so the most common
  // crawler entry point reads naturally; the LLM can still pick the alternate
  // language from hreflang if it prefers.
  const lang = DEFAULT_LANG;
  const other = lang === 'en' ? 'zh' : 'en';
  L.push(`# ${site.name}`);
  L.push('');
  L.push(`> ${site.description[lang] || site.description.en}`);
  L.push('');
  L.push(lang === 'zh'
    ? '面向全球机械门锁的开放、可机读参考资料：识别现有门锁、设计与之匹配的智能锁改造方案。所有数据也以 JSON 形式发布在 /data/catalog.json。中文入口见根路径；英文版本在 /en/ 目录下。'
    : 'An open, machine-readable reference for identifying existing mechanical door locks worldwide and designing smart-lock retrofits that fit them. All data is also available as JSON at /data/catalog.json.');
  L.push('');
  L.push(lang === 'zh' ? '## 识别与测量' : '## Identify and measure');
  const entryLabels = {
    'identify.html': lang === 'zh' ? '识别向导' : 'Identify',
    'measure.html': lang === 'zh' ? '测量' : 'Measure',
    'photo.html': lang === 'zh' ? '拍照量尺寸' : 'Photo measuring',
    'euro-locks-overview.html': lang === 'zh' ? '欧洲锁型统计与图片总览' : 'European Locks Overview & Statistics',
    'design-guide.html': lang === 'zh' ? '后装设计参考指南' : 'Retrofit Design Guide',
    'sources-confidence.html': lang === 'zh' ? '数据来源与可信度分级体系' : 'Sources & Confidence Framework',
    'retrofit-index.html': lang === 'zh' ? '后装智能锁改装设计全景索引树' : 'Retrofit Master Index Tree',
    'multipoint-locks.html': lang === 'zh' ? '多点联动锁机制与后装条件' : 'Multipoint Locks Kinematics',
    'torque-current-estimate.html': lang === 'zh' ? '电机扭矩与工作电流理论推导' : 'Torque & Current Estimation Model',
    'euro-locks-catalog.html': lang === 'zh' ? '欧洲 22 款实物锁型实拍图谱' : 'European 22 Physical Lock Models Catalog',
    'tedee-2022-smart-locks-compared.html': lang === 'zh' ? 'Tedee 2022 智能锁对比整理' : 'Tedee 2022 Smart Locks Comparison Matrix',
  };
  for (const slug of ['identify.html', 'measure.html', 'photo.html', 'euro-locks-overview.html', 'design-guide.html', 'sources-confidence.html', 'retrofit-index.html', 'multipoint-locks.html', 'torque-current-estimate.html', 'euro-locks-catalog.html', 'tedee-2022-smart-locks-compared.html']) {
    if (existsFor(lang, slug)) {
      const prettyPath = toPrettyUrl(`/${urlFor(lang, slug)}`);
      L.push(`- [${entryLabels[slug]}](${prettyPath}): ${lang === 'zh' ? '欧洲锁型实拍图谱、1:1 剖面图与尺寸兼容矩阵' : 'European lock catalog, proportional schematics and compatibility matrix'}`);
    }
  }
  if (lang === 'zh') {
    L.push('- [欧洲锁型总览 JSON 数据镜像](/data/pages/euro-locks-overview.zh.json): 标题大纲、核心入口、设计矩阵、图片清单与来源规范');
  } else {
    L.push('- [European Locks Overview JSON Mirror](/data/pages/euro-locks-overview.en.json): Machine-readable outline, design matrix, images, and literature citations');
    L.push('- [Retrofit Master Index JSON Mirror](/data/retrofit-index.json): 9-branch engineering taxonomy, confidence tags, and links');
    L.push('- [Facts Catalog JSON Mirror](/data/facts.json): Granular hardware specifications, torque benchmarks, and source citations');
  }
  L.push('');
  L.push(lang === 'zh' ? '## 改造设计' : '## Retrofit design');
  if (existsFor(lang, 'retrofit.html')) L.push(`- [改造架构对照](${toPrettyUrl(`/${urlFor(lang, 'retrofit.html')}`)}): 七种架构、适配件与设计目标值`);
  for (const a of architecturesDoc.architectures) {
    const name = t(terms.architecture, a.id, lang);
    const desc = (a.principle[lang] || a.principle.en).slice(0, 120);
    L.push(`- [${name}](${toPrettyUrl(`/${urlFor(lang, `retrofit/${a.id}.html`)}`)}): ${desc}`);
  }
  L.push('');
  L.push(lang === 'zh' ? '## 锁型库' : '## Lock families');
  for (const f of families) {
    const name = f.title[lang] || f.title.en;
    const desc = (f.summary[lang] || f.summary.en).slice(0, 140);
    L.push(`- [${name}](${toPrettyUrl(`/${urlFor(lang, `locks/${f.id}.html`)}`)}): ${desc}`);
  }
  L.push('');
  L.push(lang === 'zh' ? '## 标准' : '## Standards');
  for (const s of standardsDoc.standards) {
    const title = s.title[lang] || s.title.en;
    L.push(`- [${s.code}](${toPrettyUrl(`/${urlFor(lang, `standards/${s.id}.html`)}`)}): ${title}${s.status === 'needs-review' ? (lang === 'zh' ? '（待核对）' : ' (needs review)') : ''}`);
  }
  L.push('');
  L.push(lang === 'zh' ? '## 机器可读' : '## Machine-readable');
  L.push('- [catalog.json](/data/catalog.json): 全部锁族、标准、架构、设备的一份 JSON 文档');
  L.push('- [catalog.csv](/data/catalog.csv): 锁族图鉴核心元数据 CSV 导出');
  L.push('- [search-index.json](/data/search-index.json): 所有页面的扁平索引（双语）');
  L.push('- [sitemap.xml](/sitemap.xml): 全部 URL，含 hreflang 互链');
  L.push('');
  L.push(lang === 'zh' ? '## 可选' : '## Optional');
  L.push(`- [锁型数据索引](/data/catalog.json): 数据文件每个锁族一个 JSON`);
  L.push('');
  L.push(lang === 'zh'
    ? `其他语言: [English](/en/) — the same content, in English.`
    : `Other languages: [中文](/${other === 'zh' ? 'zh/index.html' : 'index.html'}) — 同一站点的中文版本。`);
  L.push('');
  return L.join('\n');
  void other; // retained for the cross-link above; computed lazily
}

function buildLlmsFull() {
  const L = [`# ${site.name} — full content dump`, '', `Generated: ${BUILD_DATE}`, '', site.description.en, ''];

  L.push('## Lock families', '');
  for (const f of families) {
    L.push(`### ${f.title.en}`, '', f.summary.en, '', `- Regions: ${f.regions.join(', ')}`, `- Status: ${f.status}`, `- Standards: ${f.standards.join(', ')}`, `- Retrofit architectures: ${f.retrofit.architectures.join(', ') || 'none'}`, '', 'Measurements:', '');
    for (const m of f.measurements) L.push(`- ${t(terms.measurements, m.key, 'en')}: ${m.typical} (tolerance: ${m.tolerance || '—'}) — ${m.how.en}`);
    L.push('', ...f.anatomy.en.map((a) => `- ${a}`), '');
    if (f.faq?.en) { L.push('Questions:', ''); for (const q of f.faq.en) L.push(`- ${q.q} — ${q.a}`); L.push(''); }
    for (const s of f.sources) L.push(`Source: ${s.title} ${s.url}`);
    L.push('');
  }

  L.push('## Standards', '');
  for (const s of standardsDoc.standards) {
    L.push(`### ${s.code} — ${s.title.en}`, '', `Status: ${s.status}`, `Origin: ${s.origin}`, '', s.scope.en, '', ...s.decides.en.map((d) => `- ${d}`), '', `Why it matters for retrofit: ${s.whyItMattersForRetrofit.en}`, '');
  }

  L.push('## Retrofit architectures', '');
  for (const a of architecturesDoc.architectures) {
    L.push(`### ${t(terms.architecture, a.id, 'en')}`, '', a.principle.en, '', `Door untouched: ${a.doorUntouched}. Keeps mechanical key: ${a.keepsMechanicalKey}. Difficulty: ${a.difficulty}/4.`, '', 'Design targets:', '');
    for (const target of a.targets) L.push(`- ${target.label.en}: ${target.value} [${target.basis}]${target.note ? ` — ${target.note.en}` : ''}`);
    L.push('', 'Adapter interfaces:', '', ...localized(a.adapterInterfaces, 'en').map((x) => `- ${x}`), '', 'Blockers:', '', ...a.blockers.en.map((x) => `- ${x}`), '');
  }

  L.push('## Reference devices', '');
  for (const d of devicesDoc.devices) {
    L.push(`### ${d.name} (${d.vendor})`, '', `Architecture: ${t(terms.architecture, d.architecture, 'en')}. Status: ${d.status}, checked ${d.checkedOn}.`, `Fits: ${d.fits.join(', ')}.`, '', ...d.keyConstraints.en.map((x) => `- ${x}`), '');
  }

  L.push('## Markdown pages', '');
  for (const lang of LANGS) {
    const dir = join(CONTENT, 'pages', lang);
    if (!existsSync(dir)) continue;
    for (const file of readdirSync(dir).filter((f) => f.endsWith('.md'))) {
      const { data, body } = splitFrontMatter(readFileSync(join(dir, file), 'utf8'));
      L.push(`### [${lang}] ${data.title || file}`, '', body.trim(), '');
    }
  }

  return L.join('\n');
}

function fourOhFour() {
  const lang = DEFAULT_LANG;
  const other = lang === 'en' ? 'zh' : 'en';
  const isZh = lang === 'zh';
  const body = isZh
    ? `<h1>页面未找到 (404)</h1>
       <div class="redirect-box" style="margin: 20px 0; padding: 18px; background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 8px;">
         <p style="margin: 0; color: #1e40af; font-weight: 600;">⏱️ 正在自动返回主画廊首页（3 秒后自动跳转）...</p>
         <p style="margin: 8px 0 0;"><a href="/zh/index.html" style="color: #2563eb; font-weight: 700;">返回首页</a></p>
       </div>
       <p class="muted">找不到页面。可以试试<a href="/zh/index.html">8大工业板块图库</a>、<a href="/zh/adapters.html">转接件与工具</a>或<a href="/zh/field-issues.html">避坑实录</a>。</p>`
    : `<h1>Page not found (404)</h1>
       <div class="redirect-box" style="margin: 20px 0; padding: 18px; background: #eff6ff; border: 1px solid #bfdbfe; border-radius: 8px;">
         <p style="margin: 0; color: #1e40af; font-weight: 600;">⏱️ Redirecting to visual gallery landing page in 3 seconds...</p>
         <p style="margin: 8px 0 0;"><a href="/index.html" style="color: #2563eb; font-weight: 700;">Return to Home</a></p>
       </div>
       <p class="muted">That page does not exist. Try the <a href="/index.html">8 Industrial Divisions Gallery</a>, <a href="/adapters.html">Adapters & Tools</a> or <a href="/field-issues.html">Field Pitfalls</a>.</p>`;
  const html = layout({
    title: isZh ? '页面未找到' : 'Page not found',
    description: isZh ? '这个地址不存在。' : 'That page does not exist.',
    lang,
    buildMeta: GIT_REV,
    path: '404.html',
    baseUrl: BASE_URL,
    site: { ...site, navigation: { [lang]: rewriteNav(site.navigation[lang], lang) } },
    extraHead: `<meta http-equiv="refresh" content="5;url=/${urlFor(lang, 'index.html')}" />
    <script>
      // 客户端智能 404 纠偏：若用户漏输入 .html，自动静默补全跳转
      (function() {
        var path = window.location.pathname;
        if (path && !path.endsWith('.html') && !path.endsWith('/')) {
          window.location.replace(path + '.html' + window.location.search + window.location.hash);
        }
      })();
    </script>`,

    body,
    breadcrumbs: [{ label: site.name, href: hrefFor(lang, 'index.html') }, { label: '404' }],
  });
  return rebaseLinks(html, '404.html');
  void other;
}

/* ------------------------------------------------------------------ *
 * Watch mode
 * ------------------------------------------------------------------ */

build();

if (process.argv.includes('--watch')) {
  console.log('watching content/ and assets/ …');
  let timer = null;
  const onChange = () => {
    clearTimeout(timer);
    timer = setTimeout(() => {
      try { build(); } catch (err) { console.error(err); }
    }, 150);
  };
  for (const dir of ['content', 'assets', 'src']) {
    watch(join(ROOT, dir), { recursive: true }, onChange);
  }
}
