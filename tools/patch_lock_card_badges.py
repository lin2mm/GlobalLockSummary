with open('build.mjs') as f:
    code = f.read()

# Let's locate the badges inside renderGalleryCard
old_badge_chunk = '''        <div style="display: flex; gap: 4px; align-items: center;">
          <span class="gallery-card__id" style="font-family: var(--font-mono, monospace); font-weight: 700; font-size: 0.72rem;">${escapeHtml(item.id)}</span>
          ${isMainstream 
            ? `<span style="background: #0B1D47; color: #ffffff; font-size: 0.68rem; font-weight: 700; padding: 2px 7px; border-radius: 3px; letter-spacing: 0.03em; box-shadow: 0 1px 3px rgba(0,0,0,0.2);">★ ${isZh ? '主流基准' : 'MAINSTREAM'}</span>` 
            : `<span style="background: #e2e8f0; color: #64748b; font-size: 0.65rem; font-weight: 600; padding: 2px 6px; border-radius: 3px; border: 1px solid #cbd5e1;">${isZh ? '非主流/小众' : 'NICHE'}</span>`}
        </div>'''

new_badge_chunk = '''        <div style="display: flex; gap: 4px; align-items: center;">
          <span class="gallery-card__id" style="font-family: var(--font-mono, monospace); font-weight: 700; font-size: 0.72rem;">${escapeHtml(item.id)}</span>
          ${item.status === 'needs-review'
            ? `<span style="background: #fef3c7; color: #b45309; font-size: 0.65rem; font-weight: 700; padding: 2px 6px; border-radius: 3px; border: 1px solid #fde68a;">${isZh ? '待核' : 'PENDING'}</span>`
            : (isMainstream 
                ? `<span style="background: #0B1D47; color: #ffffff; font-size: 0.68rem; font-weight: 700; padding: 2px 7px; border-radius: 3px; letter-spacing: 0.03em; box-shadow: 0 1px 3px rgba(0,0,0,0.2);">★ ${isZh ? '已核实' : 'VERIFIED'}</span>` 
                : `<span style="background: #e2e8f0; color: #475569; font-size: 0.65rem; font-weight: 600; padding: 2px 6px; border-radius: 3px; border: 1px solid #cbd5e1;">${isZh ? '已核实' : 'VERIFIED'}</span>`)}
        </div>'''

assert old_badge_chunk in code, "old_badge_chunk not found"
code = code.replace(old_badge_chunk, new_badge_chunk)

with open('build.mjs', 'w') as f:
    f.write(code)

print("Updated lock cards with verified/pending status badges.")
