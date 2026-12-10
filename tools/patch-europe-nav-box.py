with open('build.mjs') as f:
    code = f.read()

target = """          <div style="display: flex; gap: 12px; flex-wrap: wrap;">
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #2563eb; color: #fff;" href="${isZh ? '/zh/indigenous-guides.html#de-at-ch' : '/en/indigenous-guides.html#de-at-ch'}">
              🇩🇪 ${isZh ? '直达德语区五金术语与避坑指南 →' : 'German Hardware Guide →'}
            </a>
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #3b82f6; color: #fff;" href="${isZh ? '/zh/indigenous-guides.html#fr-be' : '/en/indigenous-guides.html#fr-be'}">
              🇫🇷 ${isZh ? '直达法语区五金术语与避坑指南 →' : 'French Hardware Guide →'}
            </a>
          </div>"""

replacement = """          <div style="display: flex; gap: 12px; flex-wrap: wrap;">
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #0f172a; color: #fff;" href="${isZh ? '/zh/euro-locks-overview.html' : '/en/euro-locks-overview.html'}">
              📊 ${isZh ? '欧洲锁型统计与图片总览单页 →' : 'European Locks Overview & Matrix →'}
            </a>
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #2563eb; color: #fff;" href="${isZh ? '/zh/indigenous-guides.html#de-at-ch' : '/en/indigenous-guides.html#de-at-ch'}">
              🇩🇪 ${isZh ? '直达德语区五金术语与避坑指南 →' : 'German Hardware Guide →'}
            </a>
            <a class="block-hero__btn" style="font-size: 0.8rem; padding: 6px 14px; background: #3b82f6; color: #fff;" href="${isZh ? '/zh/indigenous-guides.html#fr-be' : '/en/indigenous-guides.html#fr-be'}">
              🇫🇷 ${isZh ? '直达法语区五金术语与避坑指南 →' : 'French Hardware Guide →'}
            </a>
          </div>"""

if target in code:
    code = code.replace(target, replacement, 1)
    with open('build.mjs', 'w') as f:
        f.write(code)
    print("Patched europe5 category box to link to euro-locks-overview.html")
else:
    print("Target not found!")
