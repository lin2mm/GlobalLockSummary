with open('build.mjs', 'r', encoding='utf-8') as fp:
    c = fp.read()

target = """  const statusClass = item.status === 'R1' ? 'gallery-card__status--r1' : (item.status === 'R2' ? 'gallery-card__status--r2' : 'gallery-card__status--r0');
  const statusText = (lang === 'zh' ? item.statusZh || item.status : item.statusEn || item.status) || 'R0';"""

replacement = """  // P7 & P17: 4 accessible confidence/audit tiers (color + icon + text)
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
  }"""

if target in c:
    c = c.replace(target, replacement, 1)
    # Also replace `<span class="gallery-card__status ${statusClass}">${escapeHtml(statusText)}</span>` with `${statusBadgeHtml}`
    c = c.replace('<span class="gallery-card__status ${statusClass}">${escapeHtml(statusText)}</span>', '${statusBadgeHtml}', 1)
    with open('build.mjs', 'w', encoding='utf-8') as fp:
        fp.write(c)
    print("build.mjs successfully updated with P7/P17 status badges!")
else:
    print("target not found in build.mjs")

