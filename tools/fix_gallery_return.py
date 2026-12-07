with open("build.mjs", "r", encoding="utf-8") as f:
    code = f.read()

target = """    </div>`;
  })()
}"""

replacement = """    </div>`;
  })();

  return `
  ${flowBanner}
  <div class="gallery-wall gallery-wall--pure-portal">
    <div class="gallery-portal-section">
      ${portalCards}
    </div>
  </div>
  <script src="/assets/js/portal-shortcuts.js" defer></script>`;
}"""

if target in code:
    code = code.replace(target, replacement)
    with open("build.mjs", "w", encoding="utf-8") as f:
        f.write(code)
    print("Fixed galleryFragment return statement successfully!")
else:
    print("Target block not found!")
