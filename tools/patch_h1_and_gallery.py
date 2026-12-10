with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

# Let us find galleryFragment return statement
old_return = """  return `
  ${flowBanner}
  <div class="gallery-wall gallery-wall--pure-portal">
    <div class="gallery-portal-section">
      ${portalCards}
    </div>
  </div>
  <script src="/assets/js/portal-shortcuts.js" defer></script>`;"""

new_return = """  const homeHeroHeader = `
  <header class="home-hero" style="margin-bottom: 24px;">
    <h1 style="font-size: 1.85rem; font-weight: 800; color: var(--th-bg, #0f172a); margin: 0 0 10px; line-height: 1.25;">${escapeHtml(h1Title)}</h1>
    <p style="font-size: 0.95rem; color: #475569; margin: 0; line-height: 1.5; max-width: 860px;">${escapeHtml(h1Subtitle)}</p>
  </header>`;

  return `
  ${homeHeroHeader}
  ${flowBanner}
  <div class="gallery-wall gallery-wall--pure-portal">
    <div class="gallery-portal-section">
      ${portalCards}
    </div>
  </div>
  <script src="/assets/js/portal-shortcuts.js" defer></script>`;"""

if old_return in code:
    code = code.replace(old_return, new_return)
    print("Added homeHeroHeader with H1 to galleryFragment return statement!")
else:
    print("WARNING: old_return not found!")

with open("build.mjs", "w", encoding="utf-8") as f:
    f.write(code)
