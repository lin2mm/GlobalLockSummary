/**
 * Page shell: <head> metadata, navigation, breadcrumbs, JSON-LD, footer.
 * Everything an AI crawler or a search engine needs lives here.
 */

const SITE_URL = 'https://globallocksummary.org'; // replaced when a domain is bound; Pages URL used until then

function esc(value) {
  return String(value ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function jsonLd(obj) {
  return `<script type="application/ld+json">${JSON.stringify(obj, null, 2)}</script>`;
}

/**
 * @param {object} opts
 * @param {string} opts.title
 * @param {string} opts.description
 * @param {string} opts.lang         BCP-47, e.g. "en" or "zh"
 * @param {string} opts.path         URL path relative to site root, e.g. "identify.html"
 * @param {string} opts.baseUrl      Absolute base URL for this deployment
 * @param {object} opts.site         Site config from content/site.json
 * @param {string} opts.body         Already-rendered inner HTML
 * @param {Array}  [opts.breadcrumbs]
 * @param {Array}  [opts.alternates]  [{lang, path}] for hreflang
 * @param {Array}  [opts.jsonLdBlocks]
 * @param {string} [opts.extraHead]
 * @param {string} [opts.toc]
 */
export function layout(opts) {
  const {
    title, description, lang = 'en', path, baseUrl, site, body,
    breadcrumbs = [], alternates = [], jsonLdBlocks = [], extraHead = '', toc = '', buildMeta = '',
  } = opts;

  const url = `${baseUrl}/${path}`.replace(/([^:])\/{2,}/g, '$1/');
  const nav = (site.navigation[lang] || site.navigation.en || []).map((item) => {
    const href = item.href.split('#')[0].replace(/^\/+/, '');
    const active = href === path || (path.endsWith('/') && `${href}index.html` === path)
      ? ' aria-current="page"' : '';
    return `<a class="nav__link" href="${esc(item.href)}"${active}>${esc(item.label)}</a>`;
  }).join('\n          ');

  const product = site.product && site.product.url
    ? {
        url: site.product.url,
        label: site.product.label?.[lang] || site.product.label?.en || '',
        note: site.product.note?.[lang] || site.product.note?.en || '',
      }
    : null;

  const feedbackTerms = site.feedback || {};
  const feedbackI18n = {
    title: feedbackTerms.title?.[lang] || feedbackTerms.title?.en || 'Engineer feedback',
    hint: feedbackTerms.hint?.[lang] || feedbackTerms.hint?.en || '',
    category: feedbackTerms.category?.[lang] || feedbackTerms.category?.en || 'Feedback type',
    categories: Object.fromEntries(Object.entries(feedbackTerms.categories || {}).map(([key, value]) => [key, value[lang] || value.en || key])),
    message: feedbackTerms.message?.[lang] || feedbackTerms.message?.en || 'Message',
    openIssue: feedbackTerms.openIssue?.[lang] || feedbackTerms.openIssue?.en || 'Open GitHub issue',
    copy: feedbackTerms.copy?.[lang] || feedbackTerms.copy?.en || 'Copy feedback',
    copied: feedbackTerms.copied?.[lang] || feedbackTerms.copied?.en || 'Copied',
    note: feedbackTerms.note?.[lang] || feedbackTerms.note?.en || '',
  };
  const feedbackData = JSON.stringify(feedbackI18n).replace(/'/g, '&#39;');
  const isZh = lang === 'zh';
  const emailSubject = isZh ? `【GlobalLockSummary 工程师直接反馈】${esc(title)}` : `[GlobalLockSummary Engineering Feedback] ${esc(title)}`;
  const inputFieldName = isZh ? '反馈建议与纠错内容' : 'feedback_message';
  const urlFieldName = isZh ? '来源子页面直达链接 (Clickable URL)' : 'source_page_url';
  const titleFieldName = isZh ? '页面标题与层级' : 'page_title_and_path';

  const formUrl = site.feedbackFormUrl || '';
  const externalFormBtn = `<a data-feedback-form-link href="${esc(formUrl || '#')}" target="_blank" rel="noopener noreferrer" style="display: ${formUrl ? 'inline-block' : 'none'}; padding: 7px 12px; font-size: 0.82rem; background: #f1f5f9; color: #1e293b; border: 1px solid #cbd5e1; border-radius: 4px; text-decoration: none; white-space: nowrap; font-weight: 500;">${isZh ? '备用需求表单 ↗' : 'Fallback Form ↗'}</a>`;

  const privacyNote = `<div style="width: 100%; font-size: 0.72rem; color: #64748b; margin-top: 4px;">${isZh ? '隐私说明：反馈内容仅用于锁型兼容分析与工程纠错；数据保留期限待定；若使用第三方表单工具则由该工具处理。' : 'Privacy Note: Feedback is used solely for lock compatibility & technical corrections. Retention period to be determined. Third-party forms are processed by the respective provider.'}</div>`;

  const feedback = `<section class="feedback feedback--ultra-compact" id="feedback" data-feedback data-page-title="${esc(title)}" data-page-path="${esc(path)}" data-i18n='${feedbackData}' style="margin-top: 2rem; padding: 1.25rem 1.5rem; background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 8px;">
    <div style="max-width: 960px; margin: 0 auto;">
      <div style="margin-bottom: 0.75rem;">
        <span style="display: inline-block; font-size: 0.72rem; font-weight: 700; color: #1d4ed8; background: #dbeafe; padding: 2px 6px; border-radius: 4px; text-transform: uppercase; margin-bottom: 0.35rem;">
          ${isZh ? 'COMMUNITY &amp; FEEDBACK · 信息补充与反馈' : 'COMMUNITY &amp; FEEDBACK'}
        </span>
        <h2 style="font-size: 1.15rem; font-weight: 800; color: #0B1D47; margin: 0 0 0.25rem; line-height: 1.35;">
          ${isZh ? '帮助完善 GlobalLockSummary' : 'Help Improve GlobalLockSummary'}
        </h2>
        <p style="font-size: 0.88rem; color: #334155; margin: 0 0 0.5rem; line-height: 1.5;">
          ${isZh
            ? '发现缺少的信息？无论是门锁使用者、安装人员、产品工程师还是行业研究者，都可以直接提交锁型资料、尺寸更正、功能需求或避坑建议：'
            : 'Spot missing specs? Whether you are a homeowner, installer, hardware engineer, or researcher, submit missing lock data, dimension corrections, feature requests, or installation tips directly:'}
        </p>
        <p style="font-size: 0.8rem; color: #475569; margin: 0 0 0.75rem; line-height: 1.45;">
          ${isZh
            ? '可提交缺少的锁型与品牌、实测公差与图纸、纠错或功能建议。需要了解完整协作规范？'
            : 'Submit missing lock families, measured tolerances, CAD references, or feature requests. Need contribution details?'}
          <a href="${isZh ? '/zh/contribute.html' : '/en/contribute.html'}" style="color: var(--color-brand-blue, #1d4ed8); text-decoration: underline; font-weight: 600;">
            ${isZh ? '了解如何参与 →' : 'Learn how to contribute &rarr;'}
          </a>
        </p>
      </div>

      <div class="feedback__one-click-form" style="display: flex; gap: 8px; align-items: center; width: 100%; flex-wrap: wrap;">
        <span style="font-size: 0.82rem; font-weight: 700; color: #0B1D47; white-space: nowrap; display: flex; align-items: center; gap: 4px;">
          💬 ${isZh ? '直接提交信息补充与建议' : 'Submit Feedback &amp; Data'}:
        </span>
        <input type="text" data-feedback-hp style="display: none !important;" tabindex="-1" autocomplete="off" aria-hidden="true" />
        <input type="text" data-feedback-message placeholder="${isZh ? '写下缺少的锁型、实测尺寸纠错或功能建议（站内直接提交，自动附带页面链接）...' : 'Type missing specs, dimension corrections, or requests (direct submission, page URL auto-attached)...'}"
          style="flex: 1; min-width: 220px; padding: 7px 12px; border: 1px solid #cbd5e1; border-radius: 4px; font-size: 0.82rem; background: #fff;" />
        <button type="button" data-feedback-submit style="padding: 7px 18px; font-size: 0.82rem; background: #0B1D47; color: #fff; border: 1px solid #0B1D47; border-radius: 4px; cursor: pointer; white-space: nowrap; font-weight: 600;">
          ${isZh ? '直接提交' : 'Submit'}
        </button>
        <button type="button" data-feedback-copy style="display: none; padding: 7px 12px; font-size: 0.82rem; background: #fff; color: #475569; border: 1px solid #cbd5e1; border-radius: 4px; cursor: pointer; white-space: nowrap;">
          ${isZh ? '复制反馈' : 'Copy'}
        </button>
        ${externalFormBtn}
        <span data-feedback-status style="font-size: 0.80rem; font-weight: 500;"></span>
        ${privacyNote}
      </div>
    </div>
  </section>`;

  const langLinks = alternates.map((alt) => {
    const label = site.languages[alt.lang]?.label || alt.lang;
    const isCurrent = alt.lang === lang;
    return `<a class="langswitch__link${isCurrent ? ' is-current' : ''}" href="${esc(alt.href)}" lang="${esc(alt.lang)}" hreflang="${esc(alt.lang)}"${isCurrent ? ' aria-current="true"' : ''}>${esc(label)}</a>`;
  }).join('\n          ');


  // N5: Unified Engineering Disclaimer Banner for Key Research Pages
  const isHomePage = !path || path === 'index.html' || path === 'zh/index.html' || path === 'en/index.html' || path === 'zh' || path === 'en' || path === 'zh/' || path === 'en/' || path === '/' || path === '';
  const isKeyResearchPage = !isHomePage && (['competitors', 'locks', 'torque'].some(p => (path && path.toLowerCase().includes(p))) || (path && path.toLowerCase().includes('index') && !path.toLowerCase().endsWith('index.html')));
  const unifiedDisclaimer = isKeyResearchPage ? `
    <div class="wrap" style="margin: 10px auto 16px; padding: 10px 16px; background: #f8fafc; border: 1px solid #cbd5e1; border-left: 4px solid #0B1D47; border-radius: 4px; font-size: 0.82rem; color: #334155; line-height: 1.5;">
      ${lang === 'zh'
        ? '⚖️ <strong>研发参考声明：</strong>本站为研发参考资料：未标注来源的数值为工程假设或待核，请以官方资料和自测为准；发现问题请使用页面的反馈入口。'
        : '⚖️ <strong>Engineering Reference Disclaimer:</strong> This portal provides R&D engineering reference data. Values without cited sources represent engineering hypotheses or pending verification; refer to official documentation and bench testing. Report discrepancies via the feedback widget.'}
    </div>` : '';

  const crumbs = breadcrumbs.length
    ? `<nav class="breadcrumbs" aria-label="Breadcrumb"><ol>${breadcrumbs
        .map((c, idx) => (idx === breadcrumbs.length - 1
          ? `<li aria-current="page">${esc(c.label)}</li>`
          : `<li><a href="${esc(c.href)}">${esc(c.label)}</a></li>`))
        .join('')}</ol></nav>`
    : '';

  const ldBlocks = [{
    '@context': 'https://schema.org',
    '@type': 'WebSite',
    name: site.name,
    description: site.description[lang] || site.description.en,
    url,
    inLanguage: lang,
    license: site.license,
  }]
    .concat(jsonLdBlocks.filter(Boolean))
    .map(jsonLd)
    .join('\n  ');

  return `<!doctype html>
<html lang="${esc(lang)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(title)}</title>
  <meta name="description" content="${esc(description)}">
  <link rel="canonical" href="${esc(url)}">
${alternates.map((a) => `  <link rel="alternate" hreflang="${esc(a.lang)}" href="${esc(a.href.startsWith('http') ? a.href : baseUrl + (a.href.startsWith('/') ? a.href : '/' + a.href))}">`).join('\n')}
  <meta property="og:type" content="website">
  <meta property="og:title" content="${esc(title)}">
  <meta property="og:description" content="${esc(description)}">
  <meta property="og:url" content="${esc(url)}">
  <meta property="og:site_name" content="${esc(site.name)}">
  <meta name="twitter:card" content="summary">
  <meta name="robots" content="noindex,nofollow">
  <meta name="generator" content="GlobalLockSummary build">
  <meta name="build" content="${esc(buildMeta || "")}">
  <link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/assets/css/site.css">
  <link rel="alternate" type="application/json" title="Machine-readable lock catalog" href="/data/catalog.json">
  <link rel="sitemap" type="application/xml" href="/sitemap.xml">
  ${extraHead}
  ${ldBlocks}
</head>
<body>
  <a class="skip-link" href="#main">${esc(site.ui.skipToContent[lang] || 'Skip to content')}</a>
  <header class="site-header">
    <div class="wrap site-header__inner">
      <a class="brand" href="/${lang === 'en' ? 'en/' : 'zh/'}">
        <svg class="brand__mark" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 2a5 5 0 0 0-5 5v3H6a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V11a1 1 0 0 0-1-1h-1V7a5 5 0 0 0-5-5Zm0 2a3 3 0 0 1 3 3v3H9V7a3 3 0 0 1 3-3Zm0 10a1.7 1.7 0 0 1 .9 3.1V19h-1.8v-1.9A1.7 1.7 0 0 1 12 14Z" fill="currentColor"/></svg>
        <span class="brand__text">${esc(site.name)}</span>
      </a>
      <nav class="nav" aria-label="Main">
          ${nav}
      </nav>
      <div class="site-header__actions">
        ${product ? `<a class="product-link" href="${esc(product.url)}" rel="external noopener">${esc(product.label)}</a>` : ''}
        <a class="icon-link" href="/search.html" aria-label="${esc(site.ui.search[lang] || 'Search')}">${esc(site.ui.search[lang] || 'Search')}</a>
        <div class="langswitch">${langLinks}</div>
      </div>
    </div>
  </header>

  <main id="main" class="wrap page">
    ${unifiedDisclaimer}
    ${crumbs}
    ${toc ? `<div class="page__grid"><article class="page__body">\n${body}\n</article><aside class="toc" aria-label="On this page"><p class="toc__title">${esc(site.ui.onThisPage[lang] || 'On this page')}</p><nav>${toc}</nav></aside></div>`
         : `<article class="page__body">\n${body}\n</article>`}
    ${feedback}
  </main>

  <footer class="site-footer">
    <div class="wrap site-footer__grid">
      <div>
        <p class="site-footer__title">${esc(site.name)}</p>
        <p class="site-footer__text">${esc(site.footer.tagline[lang] || site.footer.tagline.en)}</p>
      </div>
      <nav aria-label="${esc(site.footer.resourcesLabel[lang] || 'Resources')}">
        <p class="site-footer__title">${esc(site.footer.resourcesLabel[lang] || 'Resources')}</p>
        <ul class="site-footer__list">
          ${lang === "zh" ? `<li><a href="/zh/data.html">数据与下载 (Data Hub)</a></li>` : `<li><a href="/en/data.html">Data &amp; Downloads</a></li>`}

          
        </ul>
      </nav>
      <div>
        <p class="site-footer__title">${esc(site.footer.licenseLabel[lang] || 'License')}</p>
        <p class="site-footer__text">${esc(site.footer.licenseText[lang] || site.footer.licenseText.en)}</p>
      </div>
${product ? `      <div>
        <p class="site-footer__title">${esc(product.label)}</p>
        <p class="site-footer__text">${esc(product.note)}</p>
        <p class="site-footer__text"><a class="product-link product-link--footer" href="${esc(product.url)}" rel="external noopener">${esc(product.url.replace(/^https?:\/\//, '').replace(/\/$/, ''))}</a></p>
      </div>` : ''}
    </div>
    <div class="wrap site-footer__meta">
      <p style="margin: 0 0 0.65rem; font-size: 0.8rem; color: var(--color-text-muted, #64748b); line-height: 1.6;">
        ${lang === "zh"
          ? '<strong>平台定位：</strong>全球机械门锁结构与后装工程资料平台。<strong>核心叙事：</strong>现场真实门锁 → 机械结构与尺寸数据库 → 智能锁兼容性与研发方案。<strong>资料边界：</strong>参数按来源状态标注，包括官方资料（<span class="status-dot status-dot--verified" aria-hidden="true"></span>绿色）、二手参考（<span class="status-dot status-dot--secondary" aria-hidden="true"></span>黄色）、工程假设（<span class="status-dot status-dot--hypothesis" aria-hidden="true"></span>蓝色）及未获取信息（<span class="status-dot status-dot--unacquired" aria-hidden="true"></span>灰色空心），具体以对应页面说明为准。<strong>研发参考声明：</strong>本站为研发参考资料，未标注来源数值代表工程假设或待核；在制造、安装或依赖任何锁具前须对照原始标准并实测确认。防火门与疏散通道门必须保留经认证且可机械开启的逃生通道。'
          : '<strong>Platform Scope:</strong> Open engineering reference for global mechanical door locks and smart retrofit design. <strong>Core Workflow:</strong> Field physical locks &rarr; Mechanical dimension database &rarr; Retrofit compatibility analysis. <strong>Data Classification:</strong> Content is classified by source state into verified standards (<span class="status-dot status-dot--verified" aria-hidden="true"></span>green), secondary references (<span class="status-dot status-dot--secondary" aria-hidden="true"></span>yellow), engineering hypotheses (<span class="status-dot status-dot--hypothesis" aria-hidden="true"></span>blue), and unacquired data (<span class="status-dot status-dot--unacquired" aria-hidden="true"></span>gray hollow circle); specific scope is detailed on respective pages. <strong>Engineering Reference Notice:</strong> Uncited values indicate hypotheses or pending verification. Verify against original standards and physical measurements before manufacturing, installing, or relying on any lock. Fire-rated and escape-route doors must keep a certified, mechanically operable egress path.'}
      </p>
      <p style="margin: 0 0 0.5rem; font-size: 0.8rem; color: var(--color-text-muted, #64748b); line-height: 1.6;">
        ${lang === "zh"
          ? '<strong>许可与版权：</strong>本站文字与自有数据遵循 CC BY 4.0 许可开放。第三方实物照片与图纸保留原权利人版权或遵循对应来源协议，详见图源与版权页标注，不自动适用本站 CC BY 4.0。品牌名与标准编号归各自权利人所有。'
          : '<strong>License &amp; Copyright:</strong> Text and proprietary datasets are licensed under CC BY 4.0. Third-party hardware photos and engineering drawings remain copyrighted by their respective owners and do not automatically inherit CC BY 4.0. Brand names and standard designations belong to their respective holders.'}
      </p>
      <p style="margin: 0; font-size: 0.8rem;">
        <a href="${lang === "zh" ? "/zh/data.html" : "/en/data.html"}" style="color: var(--color-brand-blue, #1d4ed8); text-decoration: underline; margin-right: 1.25rem;">
          ${lang === "zh" ? '数据与下载 (Data Hub) →' : 'Data &amp; Downloads &rarr;'}
        </a>
        <a href="${lang === "zh" ? "/zh/contribute.html" : "/en/contribute.html"}" style="color: var(--color-brand-blue, #1d4ed8); text-decoration: underline; font-weight: 600;">
          ${lang === "zh" ? '了解如何参与 →' : 'Learn How to Contribute &rarr;'}
        </a>
      </p>
    </div>
  </footer>
  <script src="/assets/js/site.js" defer></script>
  <script src="/assets/js/feedback.js" defer></script>
</body>
</html>
`;
}

export function buildToc(headings, { minLevel = 2, maxLevel = 3 } = {}) {
  const items = headings.filter((h) => h.level >= minLevel && h.level <= maxLevel);
  if (items.length < 3) return '';
  return `<ul class="toc__list">${items
    .map((h) => {
      const match = /^(.*?)\s*[\(（]([A-Za-z0-9\s/&,.:+_-]+)[\)）]\s*$/.exec(h.text);
      let label = esc(h.text);
      if (match && /[\u4e00-\u9fa5]/.test(match[1]) && /[a-zA-Z]/.test(match[2])) {
        label = `<span class="bilingual-title"><span class="bilingual-title__zh">${esc(match[1].trim())}</span><span class="bilingual-title__en">${esc(match[2].trim())}</span></span>`;
      }
      return `<li class="toc__item toc__item--h${h.level}"><a href="#${h.id}">${label}</a></li>`;
    })
    .join('\n')}</ul>`;
}

export function faqJsonLd(faqItems) {
  if (!faqItems?.length) return null;
  return {
    '@context': 'https://schema.org',
    '@type': 'FAQPage',
    mainEntity: faqItems.map((f) => ({
      '@type': 'Question',
      name: f.q,
      acceptedAnswer: { '@type': 'Answer', text: f.a },
    })),
  };
}

export function techArticleJsonLd({ headline, description, url, lang, dateModified }) {
  return {
    '@context': 'https://schema.org',
    '@type': 'TechArticle',
    headline,
    description,
    url,
    inLanguage: lang,
    dateModified,
    about: { '@type': 'Thing', name: 'Mechanical door locks and smart lock retrofit' },
    proficiencyLevel: 'Beginner to professional',
  };
}

export { SITE_URL };
