# GlobalLockSummary · 跨会话与跨模型 Master 索引与工作区全景报告 (Session Index & Blueprint)

## 📌 一、项目与会话元数据 (Session Metadata)
- **项目名称**：GlobalLockSummary (全球机械门锁与免换锁智能加装工业标准知识库)
- **Session 唯一标识**：`01a0a966-globallocksummary`
- **Git 仓库与分支**：`lin2mm/GlobalLockSummary` @ `arena/01a0a966-globallocksummary`
- **最新 Commit**：`b7e3591 fix(i18n): eliminate CJK in English pages, localize Schema.org JSON-LD and add CI anti-leak guard`
- **公网发布平台**：Cloudflare Pages (`https://globallocksummary.pages.dev`)
- **核心定位**：符合 ASSA ABLOY 极简工业制图标准的硬件出海知识库、BOM 规范与防卡死工规字典

---

## 🧭 二、核心业务资产规模 (Hardware Assets Inventory)
- **全球 8 大工业板块**：4列 × 2行 黄金矩阵（北美、欧陆、澳英、日韩、东南亚、海湾GCC、拉美、南亚非洲）；
- **锁型图谱数据库 (`gallery.json`)**：74 款海外锁型，100% 具备实物拆解、1:1 蓝图、电机阻力扭矩与大都市分布；
- **一线工况避坑案例 (`installation-cases.json`)**：41 篇真实一线现场工单，覆盖打孔打样、门下垂调校与防卡阻；
- **标准转接五金 BOM (`adapters-bom.json`)**：12 款 100% 实物核实的全球改装标准五金转接件；
- **双语工程词典 (`glossary.html`)**：8 大核心机械锁具部件标准中英文对照；
- **自动化防线**：8 大自动化测试套件 (`npm test`) + 全站自主爬虫（232 页面，0 死链、0 死锚点、0 中文泄漏）。

---

## 🌳 三、Workspace 目录结构树 (Workspace Index Tree)
```
.
├── assets
│   ├── css
│   │   └── site.css
│   ├── downloads
│   │   ├── 00_AUTONOMOUS_OPTIMIZATION_LOOP.md
│   │   ├── 01_METHODOLOGY_AND_CONTEXT_MEMORY.md
│   │   ├── 02_PROJECT_PLAN_AND_CONVENTIONS.xlsx
│   │   ├── 03_GLOBAL_LOCK_DATA_INDEX.xlsx
│   │   ├── 07_VISUAL_COLOR_HIERARCHY_DESIGN.xlsx
│   │   ├── 08_HARDWARE_ADAPTERS_AND_BOM.xlsx
│   │   ├── 09_IMAGE_ASSETS_HEALTH_AUDIT.xlsx
│   │   └── 10_SMART_LOCK_RETROFIT_METHODOLOGY.md
│   ├── img
│   │   ├── diagrams
│   │   ├── gallery
│   │   ├── hero
│   │   ├── indigenous
│   │   ├── patent
│   │   ├── pitfalls
│   │   ├── tier2_product
│   │   ├── tier3_install
│   │   ├── tools
│   │   └── favicon.svg
│   └── js
│       ├── feedback.js
│       ├── gallery.js
│       ├── identify.js
│       ├── photo.js
│       ├── portal-shortcuts.js
│       ├── scoring.js
│       ├── search.js
│       └── site.js
├── content
│   ├── catalog
│   │   ├── lock-families
│   │   ├── adapters-bom.json
│   │   ├── bestseller-locks.json
│   │   ├── decision-tree.json
│   │   ├── drilling-templates.json
│   │   ├── field-issues.json
│   │   ├── gallery.json
│   │   ├── indigenous-lock-guides.json
│   │   ├── installation-cases.json
│   │   ├── japan-engraving-matrix.json
│   │   ├── lock-gap-bounty.json
│   │   ├── retrofit-architectures.json
│   │   ├── retrofit-field-failures.json
│   │   ├── smart-lock-benchmarks.json
│   │   ├── smart-locks.json
│   │   └── standards.json
│   ├── i18n
│   │   └── terms.json
│   ├── pages
│   │   ├── en
│   │   └── zh
│   └── site.json
├── data
│   └── feedback_logs.json
├── docs
│   ├── 00_AUTONOMOUS_OPTIMIZATION_LOOP.md
│   ├── 00_INDEX_TREE.md
│   ├── 00_MASTER_REPOSITORY_SUMMARY.md
│   ├── 01_METHODOLOGY_AND_CONTEXT_MEMORY.md
│   ├── 02_PROJECT_PLAN_AND_CONVENTIONS.xlsx
│   ├── 03_GLOBAL_LOCK_DATA_INDEX.md
│   ├── 03_GLOBAL_LOCK_DATA_INDEX.xlsx
│   ├── 04_GALLERY_STYLE_RESTRUCTURING_GUIDE.md
│   ├── 05_HIERARCHICAL_GALLERY_INDEX.md
│   ├── 06_ICON_DESIGN_AND_RANKING_SYSTEM.md
│   ├── 06_ICON_DESIGN_AND_RANKING_SYSTEM.xlsx
│   ├── 07_VISUAL_COLOR_HIERARCHY_DESIGN.xlsx
│   ├── 08_HARDWARE_ADAPTERS_AND_BOM.xlsx
│   ├── 09_IMAGE_ASSETS_HEALTH_AUDIT.xlsx
│   ├── 10_SMART_LOCK_RETROFIT_METHODOLOGY.md
│   ├── AUTONOMOUS_OPTIMIZATION_LOOP.md
│   ├── GALLERY_STYLE_RESTRUCTURING_GUIDE.md
│   ├── GLOBAL_LOCK_DATA_INDEX.md
│   ├── GLOBAL_LOCK_DATA_INDEX.xlsx
│   ├── METHODOLOGY_AND_CONTEXT_MEMORY.md
│   └── PROJECT_PLAN_AND_CONVENTIONS.xlsx
├── functions
│   └── api
│       └── feedback.js
├── image-search
│   ├── crushed-hollow-core-door-lock-strike-woo-1.jpg
│   ├── crushed-hollow-core-door-lock-strike-woo-2.jpg
│   ├── goal-lx-1.jpg
│   ├── goal-lx-2.jpg
│   ├── goal-lx-3.jpg
│   ├── goal-lx-4.jpg
│   ├── goal-lx-5.jpg
│   ├── godrej-ultra-rim-lock-brass-double-cylin-1.jpg
│   ├── godrej-ultra-rim-lock-brass-double-cylin-2.webp
│   ├── middle-east-mortise-door-lock-saso-brass-1.jpg
│   ├── middle-east-mortise-door-lock-saso-brass-2.jpg
│   ├── miwa-1.jpg
│   ├── miwa-13la-1.jpg
│   ├── miwa-13la-2.jpg
│   ├── miwa-13la-3.jpg
│   ├── miwa-13la-4.jpg
│   ├── miwa-13la-5.jpg
│   ├── miwa-13la-door-lock-installed-on-wooden--1.jpg
│   ├── miwa-13la-door-lock-installed-on-wooden--2.jpg
│   ├── miwa-13la-door-lock-installed-on-wooden--3.jpg
│   ├── miwa-13la-door-lock-installed-on-wooden--4.jpg
│   ├── miwa-13la-door-lock-installed-on-wooden--5.jpg
│   ├── miwa-2.jpg
│   ├── miwa-3.jpg
│   ├── miwa-4.jpg
│   ├── miwa-5.jpg
│   ├── patent-drawing-smart-lock-mounting-plate-1.webp
│   ├── patent-drawing-smart-lock-mounting-plate-2.webp
│   ├── patent-drawing-smart-lock-tailpiece-adap-1.jpg
│   ├── patent-drawing-smart-lock-tailpiece-adap-2.jpg
│   ├── smart-lock-retrofit-thumbturn-adapter-gr-1.jpg
│   ├── smart-lock-retrofit-thumbturn-adapter-gr-2.jpg
│   ├── smart-lock-retrofit-thumbturn-adapter-gr-3.jpg
│   ├── smart-lock-retrofit-thumbturn-adapter-gr-4.jpg
│   ├── smart-lock-retrofit-thumbturn-adapter-gr-5.jpg
│   ├── sun-heat-thermal-expansion-warped-door-j-1.jpg
│   └── sun-heat-thermal-expansion-warped-door-j-2.jpg
├── src
│   ├── layout.mjs
│   └── markdown.mjs
├── tests
│   ├── dynamic-nav-counter.test.mjs
│   ├── no-cjk-in-english.test.mjs
│   ├── no-duplicate-h1.test.mjs
│   ├── no-private-output.test.mjs
│   ├── no-unrendered-placeholders.test.mjs
│   ├── scoring.test.mjs
│   └── site.test.mjs
├── tools
│   ├── analyze-all-families.py
│   ├── analyze-gallery-json.py
│   ├── analyze-lock-clusters.py
│   ├── append-all-prompts-to-memory.py
│   ├── append-chamfer-guide.py
│   ├── append-hardware-readiness-en.py
│   ├── append-locksmith-jargon.py
│   ├── append-memory-all-detailed-prompts.py
│   ├── append-memory-assa-abloy-upgrade.py
│   ├── append-memory-attention-deepblue-balance.py
│   ├── append-memory-attention-hierarchy.py
│   ├── append-memory-category-clean.py
│   ├── append-memory-clean-all-issues.py
│   ├── append-memory-clean-all-screens.py
│   ├── append-memory-deep-click-and-speed.py
│   ├── append-memory-deepblue-complete.py
│   ├── append-memory-email-feedback.py
│   ├── append-memory-feedback-url.py
│   ├── append-memory-field-issues-3x2.py
│   ├── append-memory-indigenous-clean.py
│   ├── append-memory-isolation.py
│   ├── append-memory-jp-hero-door.py
│   ├── append-memory-mainstream-sort.py
│   ├── append-memory-market-and-accuracy.py
│   ├── append-memory-nav-patent-count.py
│   ├── append-memory-postmortem-42.py
│   ├── append-memory-radically-clean.py
│   ├── append-memory-rules.py
│   ├── append-memory-session-wrapup.py
│   ├── append-memory-terminology.py
│   ├── append-memory-tier2-tier3-clean.py
│   ├── append-memory-viewport-compact.py
│   ├── append-memory-visual-noise.py
│   ├── append-methodology-attention.py
│   ├── append-methodology-compliance.py
│   ├── append-methodology-visual-noise.py
│   ├── append-quick-filter-en.py
│   ├── append-rule-48.py
│   ├── append-rule-49.py
│   ├── append-rule-50.py
│   ├── append-rule-51.py
│   ├── append-rule-52.py
│   ├── append-rule-53.py
│   ├── append-rule-55.py
│   ├── append-rule-56.py
│   ├── append-rule-57.py
│   ├── append-rule-58.py
│   ├── append-rule-59.py
│   ├── append-rules-45-47.py
│   ├── assimilate-nuki-icp-loop.py
│   ├── audit-all-images.py
│   ├── audit-all-subpages.py
│   ├── audit-blue-buttons.py
│   ├── autonomous-loop.py
│   ├── autonomous-site-crawler.py
│   ├── bilingualize-all-cases-deep.py
│   ├── bilingualize-all-gallery-and-cases.py
│   ├── bilingualize-cases-and-regions.py
│   ├── bilingualize-cases.py
│   ├── bilingualize-dtm-reinforce.py
│   ├── bilingualize-field-cases-json.py
│   ├── bilingualize-field-cases-metrics.py
│   ├── bilingualize-gallery-features.py
│   ├── bilingualize-gallery-json.py
│   ├── bilingualize-gallery-matrix-details.py
│   ├── bilingualize-gallery-multipoint-and-clutch.py
│   ├── bilingualize-last-items.py
│   ├── bilingualize-scene-types.py
│   ├── bilingualize-weatherproofing.py
│   ├── check-correlation.py
│   ├── check-euro-output.py
│   ├── check-links.py
│   ├── check-locks-cjk.py
│   ├── check-patent-dual-line.py
│   ├── clean-download-hub-from-site.py
│   ├── color-optical-ranking.py
│   ├── comprehensive-audit.py
│   ├── content-cases-loop.py
│   ├── content-harvester.py
│   ├── enrich-advanced-matrix.py
│   ├── enrich-city-gearbox-loop.py
│   ├── enrich-electrical-sensor-loop.py
│   ├── enrich-en-bestseller.py
│   ├── enrich-en-templates.py
│   ├── enrich-engineering-loop.py
│   ├── enrich-reinforcement-matrix.py
│   ├── expand-4-killer-features.py
│   ├── expand-adapters-v2.py
│   ├── expand-adapters-verified.py
│   ├── expand-field-issues.py
│   ├── expand-indigenous-8-divisions-v2.py
│   ├── expand-indigenous-8-divisions.py
│   ├── expand-to-6-blocks.py
│   ├── expand-to-70-locks.py
│   ├── expand-to-8-blocks.py
│   ├── fetch-field-issues.mjs
│   ├── fix-build-syntax.py
│   ├── fix-cjk-in-build.py
│   ├── fix-gcc-matrix.py
│   ├── fix-markdown-export.py
│   ├── fix-official-sources.py
│   ├── fix-rule-54.py
│   ├── fix-sg03.py
│   ├── fix-svg-xmlns.py
│   ├── generate-adapters-bom-excel.py
│   ├── generate-adapters-gallery.py
│   ├── generate-bilingual-glossary.py
│   ├── generate-clean-adapters.py
│   ├── generate-clean-galleries.py
│   ├── generate-color-hierarchy-excel.py
│   ├── generate-data-hub-page.py
│   ├── generate-download-hub.py
│   ├── generate-field-cases-dataset.py
│   ├── generate-fit-check-widget.py
│   ├── generate-full-field-cases.py
│   ├── generate-hierarchy-index.py
│   ├── generate-icon-system-excel.py
│   ├── generate-image-audit-excel.py
│   ├── generate-master-index-excel.py
│   ├── generate-patent-and-downloads.py
│   ├── generate-patent-content.py
│   ├── generate-patent-page.py
│   ├── generate-patent-svg-diagrams.py
│   ├── generate-project-excel.py
│   ├── generate-pure-en-adapters.py
│   ├── generate-repo-master-summary.py
│   ├── generate-retrofit-methodology.py
│   ├── generate-scale-dataset.py
│   ├── generate-scale-locks.py
│   ├── generate-sync-docs.py
│   ├── generate-visitor-data-hub.py
│   ├── hide-all-github-links.py
│   ├── hide-remaining-github.py
│   ├── hide-visitor-counter.py
│   ├── icon-optical-ranking.py
│   ├── icon-ranking-selection.py
│   ├── implement-fast-nav.py
│   ├── inspect-card-bottoms.py
│   ├── inspect-render-card.py
│   ├── inspect-two-issues.py
│   ├── localize-adapters-en.py
│   ├── localize-layout-feedback.py
│   ├── localize-lock-page.py
│   ├── patch-404-smart-redirect.py
│   ├── patch-adapters-clickable-images.py
│   ├── patch-all-field-issues.py
│   ├── patch-assa-abloy-upgrade.py
│   ├── patch-bilingual-headings.py
│   ├── patch-brand-and-anchors.py
│   ├── patch-breadcrumbs-localized.py
│   ├── patch-build-6-blocks-v2.py
│   ├── patch-build-6-blocks.py
│   ├── patch-build-8-blocks-perfect.py
│   ├── patch-build-8-clean.py
│   ├── patch-build-advanced-view.py
│   ├── patch-build-bilingual-h1.py
│   ├── patch-build-blocks-full.py
│   ├── patch-build-case-metrics.py
│   ├── patch-build-case-render.py
│   ├── patch-build-color-hierarchy.py
│   ├── patch-build-comment-and-tags.py
│   ├── patch-build-door-and-weather.py
│   ├── patch-build-dynamic-nav.py
│   ├── patch-build-egress-fix.py
│   ├── patch-build-electrical-view.py
│   ├── patch-build-engineering-expand.py
│   ├── patch-build-euro-remaining-fields.py
│   ├── patch-build-full-counts.py
│   ├── patch-build-gallery-card-lang.py
│   ├── patch-build-gearbox-view.py
│   ├── patch-build-gtm-and-test.py
│   ├── patch-build-icp-view.py
│   ├── patch-build-install-gallery-cards.py
│   ├── patch-build-killer-view.py
│   ├── patch-build-ld-json.py
│   ├── patch-build-lock-page-lang.py
│   ├── patch-build-mainstream-filter2.py
│   ├── patch-build-mainstream-summary.py
│   ├── patch-build-mainstream-ui.py
│   ├── patch-build-multipoint-and-clutch.py
│   ├── patch-build-nav.py
│   ├── patch-build-patent-counter.py
│   ├── patch-build-patent-subnav.py
│   ├── patch-build-remaining-fields.py
│   ├── patch-build-safe.py
│   ├── patch-build-sample-status.py
│   ├── patch-build-scene-type-render.py
│   ├── patch-build-weatherproofing-render.py
│   ├── patch-cards-and-details.py
│   ├── patch-clean-adapters-page.py
│   ├── patch-clean-all-dark-containers.py
│   ├── patch-clean-home-and-tier2.py
│   ├── patch-clean-home-badges-and-compact.py
│   ├── patch-cluster-bottom.py
│   ├── patch-cluster-rendering.py
│   ├── patch-cluster-section-html.py
│   ├── patch-compact-adapters-and-issues.py
│   ├── patch-correct-lock-slugs.py
│   ├── patch-css-6-blocks.py
│   ├── patch-css-8-blocks-v2.py
│   ├── patch-css-8-blocks.py
│   ├── patch-deepblue-and-spec-sheet.py
│   ├── patch-detail-headings.py
│   ├── patch-en-nav-href.py
│   ├── patch-enforce-mainstream-sort.py
│   ├── patch-feedback-clean-single-line.py
│   ├── patch-feedback-direct-url.py
│   ├── patch-feedback-email-formsubmit.py
│   ├── patch-feedback-no-github.py
│   ├── patch-feedback-single-line.py
│   ├── patch-feedback-ultra-minimal.py
│   ├── patch-fit-check-into-build.py
│   ├── patch-fix-8-divisions-button.py
│   ├── patch-fix-all-screens.py
│   ├── patch-fix-clickable-cards.py
│   ├── patch-fix-duplicate-h1.py
│   ├── patch-fix-field-issues-3x2-grid.py
│   ├── patch-fix-indigenous-page-clean.py
│   ├── patch-fix-install-gallery-8blocks.py
│   ├── patch-fix-jp-43-goal-image.py
│   ├── patch-fix-jp-hero-and-attention.py
│   ├── patch-fix-jp-hero-door.py
│   ├── patch-fix-memory-8-divisions-v2.py
│   ├── patch-fix-memory-8-divisions.py
│   ├── patch-fix-template-anchors.py
│   ├── patch-fix-template-deep-links.py
│   ├── patch-gallery-en-clean.py
│   ├── patch-gallery-twoline-titles.py
│   ├── patch-get-gallery-blocks.py
│   ├── patch-hreflang-clean.py
│   ├── patch-index-counter-8.py
│   ├── patch-indigenous-complexity-badge.py
│   ├── patch-indigenous-toggle-en.py
│   ├── patch-indigenous-toggle.py
│   ├── patch-input-placeholder.py
│   ├── patch-install-gallery-contrast.py
│   ├── patch-install-gallery-latam.py
│   ├── patch-landing-strip.py
│   ├── patch-langswitch-links.py
│   ├── patch-layout-nav-dropdown.py
│   ├── patch-lines-8-blocks.py
│   ├── patch-lines-exact.py
│   ├── patch-nav-8-blocks.py
│   ├── patch-nav-8-clean.py
│   ├── patch-nav-add-patent.py
│   ├── patch-nav-and-filter-6-blocks.py
│   ├── patch-nav-indigenous-clean.py
│   ├── patch-package-json-test.py
│   ├── patch-patent-menu-retro.py
│   ├── patch-patent-page-with-diagrams.py
│   ├── patch-patent-page.py
│   ├── patch-pure-portal-4x2.py
│   ├── patch-reorder-adapters-full.py
│   ├── patch-resort-adapters-market-driven.py
│   ├── patch-sample-category-nav.py
│   ├── patch-site-test-labels.py
│   ├── patch-site-test.py
│   ├── patch-site-test2.py
│   ├── patch-standards-absolute-paths.py
│   ├── patch-streamline-adapters-full.py
│   ├── patch-streamline-category-pages.py
│   ├── patch-streamline-field-issues.py
│   ├── patch-streamline-install-gallery.py
│   ├── patch-sync-docs-8-divisions.py
│   ├── patch-torque-profiles.py
│   ├── patch-visitor-counter.py
│   ├── patch-visual-hierarchy-attention.py
│   ├── polish-indigenous-guides-layout.py
│   ├── polish-indigenous-guides-v2.py
│   ├── runner-10m.py
│   ├── save-index-tree.py
│   ├── scan-cjk-in-en.py
│   ├── serve.mjs
│   ├── standardize-retrofit-terms.py
│   ├── streamline-assa-abloy-clean.py
│   ├── test-bilingual-split.py
│   ├── trace-401-cjk.py
│   ├── trace-all-sample-cjk.py
│   ├── trace-fc.py
│   ├── trace-final-cases.py
│   ├── trace-japan-cjk.py
│   ├── trace-jp-remaining-cjk.py
│   ├── trace-lock-cjk.py
│   ├── trace-lock-details.py
│   ├── trace-lock-family-cjk.mjs
│   ├── trace-lock-family-cjk.py
│   ├── trace-lock-page.py
│   ├── trace-lock-render.py
│   ├── trace-lock-yaml-all.py
│   ├── trace-lock-yaml-measurements.py
│   ├── trace-sample-card-cjk.py
│   ├── trace-sample-remaining-cjk.py
│   ├── trace-sample-remaining-in-euro.py
│   ├── trace-sample-render.py
│   ├── trace-sample-subfields-cjk.py
│   ├── trace-sample-subfields.py
│   ├── trace-scene-type.py
│   ├── trace-the-last-cjk.py
│   ├── update-layout-icons.py
│   ├── update-memory-all-prompts.py
│   ├── update-nav-count.py
│   ├── update-optical-icons.py
│   ├── update-rule-51.py
│   ├── validate-data.mjs
│   └── visual-viewport-checker.py
├── README.md
├── build.mjs
├── package.json
└── serve.mjs

30 directories, 413 files
```

---

## 📜 四、近期 Git 提交历史 (Recent Git Commits)
```
b7e3591 fix(i18n): eliminate CJK in English pages, localize Schema.org JSON-LD and add CI anti-leak guard
8889c4f feat(glossary): add bilingual mechanical and smart retrofit engineering glossary in English and Chinese
53dab87 feat(engineering): add strike plate C2 chamfering spec, typical operational torque profiles and locksmith jargon cheat sheet
b05a42a feat(ux): deploy 30-second fit-check widget on lock detail pages, client-side 404 smart redirect and localized breadcrumbs
ec130c4 fix(crawler): resolve in-page anchor mismatches and lock header brand to current language prefix
b7dfa67 fix(nav): scope English navigation hrefs to /en/ subpath to stay within English portal
16eb3b1 fix(domain): completely white-label site to Cloudflare Pages, eliminating all visible GitHub and lin2mm references
abcd80f fix(i18n): use relative paths for langswitch links to stay on current deployment domain
808f64f feat(i18n): overhaul English portal with pure language parity, B2B cross-brand matrix, dual units and crowdfunding readiness checklist
c04e597 fix(privacy): keep internal docs and assets/downloads out of published site
53ff436 fix(privacy): completely hide visitor counters from frontend, switch to 100% silent admin-only Cloudflare Web Analytics
64cbb13 feat(analytics): integrate lightweight privacy-first visitor counter (PV/UV/Page Views) and document Cloudflare Web Analytics
ba2aed0 docs: create comprehensive repository master summary and asset directory in docs/00_MASTER_REPOSITORY_SUMMARY.md
6890e00 docs: persist complete workspace & repository architecture index tree to docs/00_INDEX_TREE.md
7d091d8 fix(gallery): de-noise adapter cards with micro-tags, fix duplicate link text in field-issues, and unify 3-col industrial layout
2f14400 feat(typography): auto-split bilingual headings into dual-line presentation across all markdown pages and TOC sidebar
ec6af4b feat(lock-page): add industrial cluster jump bar and sync subcategory TOC for long lock-family pages
8c5b63c fix(gallery): enable full image click penetration for field-issues & adapters, unify lock-family semantic heading hierarchy, audit 229 subpages
2be7b57 feat(layout): redesign patent avoidance page with ASSA ABLOY spec layout and sync methodology memory
ca78f30 style(gallery): display Chinese title on row 1 with prominent typography and English standard on row 2
```

### Milestone: European Locks Statistics & Overview Single-Page Architecture (2026-12-07 08:48:00 UTC)
- **新增中英双语总览单页**：
  - 中文页面：`content/pages/zh/euro-locks-overview.md` -> `/zh/euro-locks-overview.html`
  - 英文页面：`content/pages/en/euro-locks-overview.md` -> `/en/euro-locks-overview.html`
- **新增工程图表与模版资产**：
  - `assets/img/diagrams/euro-profile-comparison.svg`：1:1 同比例欧标水滴、英标椭圆、瑞士圆柱、北欧椭圆剖面叠放图
  - `assets/templates/lock_measurement_template.csv`：26 字段中英双语现场测量工规模版
- **构建守卫升级**：
  - `build.mjs` 接入 Image Asset Verification Guard，100% 穿透校验全站 235 个 HTML 页面的每张图片
- **质量全绿**：
  - 8 大自动化测试套件全绿，自主爬虫 0 死链、0 锚点错位、0 跨语言泄漏。

### Milestone: European Locks Literature-Based Correction & Verification (2026-09-18)
- **严格基于文献修正尺寸与图纸**：
  - 欧标圆柱截面 17×33×10 mm（ABLOY 数据表，经 Seam 转述）；
  - 瑞士圆柱 Ø22 mm（ASSA ABLOY 图纸，具体工程含义待核）；
  - 英国椭圆 18×32 mm 明确标注“UNION 2×1/2×8 经销商资料示例，非通用”；
  - 北欧五金截面因无权威标准图纸已彻底删除，改为 SimonsVoss 3061（旋钮 Ø30mm，外 41.3mm，内 31.9mm）与 SALTO DLok Scandinavian（60×61mm）；
  - 自绘 SVG 修正为“按文献给出的截面尺寸绘制的示意图”，并为每个截面标注尺寸来源与可信度；
- **智能锁整机尺寸与扭矩回归 Tedee 2022 历史厂商资料**：
  - 高：Danalock Ø59、Nuki 110、Tedee Ø45、Yale Linus 150 mm；宽 59、60、45、58 mm；深 68、60、55、58 mm；
  - 扭矩严格表述为“四款都达到 1.2 N·m，Tedee 称可达 1.5 N·m”；彻底清除无来源扭矩与尺寸；
  - 欧标四款均兼容（Nuki 与 Yale 仅在具备“紧急功能”时可不用转接器）；北欧四款均有产品版本或转接器；美标仅 Danalock 产品版本；
- **扣盒深度与安规逃生标准边界明确**：
  - 美标 ANSI 配套监测扣（SDC MS 系列）标明仅厂商参考，不适用于欧洲；欧洲扣盒深度标“未获取，必须现场实测”，互链 C2 倒角工规；
  - EN 179 对应熟悉用户的紧急出口装置（防惊慌对应 EN 1125，待核分类）；EN 1303 与 DIN 18252 应急离合条款无正文时标“待核”；防火逃生统一提示“必须保留经认证的、可机械开启的逃生通道，改装前须取得门系统方批准”；
- **外部可发现性与索引闭环**：
  - 欧洲单页写入首页 /zh/categories/europe5.html 导航入口；
  - 写入 `sitemap.xml`、`llms.txt` 与 `data/catalog.json#pagesIndex`；
- **编制复核清单**：
  - 新增 `docs/11_UNVERIFIED_ITEMS_AND_FIELD_PENDING_LIST.md` 供人工持续跟进复核。

### Milestone 2026-12-07: European Overview Streamlining, Subpages Decoupling & Lock Families Expansion (17 Families)
- **Status**: Completed & Verified
- **Scope**:
  1. Streamlined `/zh/euro-locks-overview` and `/en/euro-locks-overview`: First screen shows 1-sentence intro, literature-based 1:1 cross-section schematic SVG, and 4 primary core portals; safety warnings moved to bottom collapsible details.
  2. Subpage Decoupling: Created `/zh/euro-locks-catalog` (and `/en/`) with 22 normalized physical models (eliminated duplicate IDs EU-37/EU-38, removed AU-39, unified UK codes, zero duplicate images, placeholder fallback); created `/zh/tedee-2022-smart-locks-compared` (and `/en/`) with Tedee 2022 captured text and reproduced plain-text matrices.
  3. Integrated 2 New Lock Families: `nordic-oval-cylinder` and `swiss-round-cylinder` (total lock families expanded to 17; gallery items maintained at 74).
  4. URL Pretty Canonicalization: Clean URLs without `.html` in sitemap.xml, canonical, hreflang, and llms.txt.
  5. JSON Mirrors: Emitted `/data/pages/euro-locks-overview.zh.json` and `.en.json`.
