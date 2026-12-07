svg_content = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 260" width="400" height="260">
  <rect width="400" height="260" fill="#f1f5f9"/>
  <rect x="20" y="20" width="360" height="220" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="6 6"/>
  <circle cx="200" cy="105" r="32" fill="#e2e8f0"/>
  <path d="M190 100 A10 10 0 0 1 210 100 L210 120 L190 120 Z" fill="#94a3b8"/>
  <circle cx="200" cy="95" r="4" fill="#64748b"/>
  <text x="200" y="160" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="600" fill="#475569">暂无实拍图 / No Photo Available</text>
  <text x="200" y="185" text-anchor="middle" font-family="system-ui, -apple-system, sans-serif" font-size="12" fill="#94a3b8">等待一线锁匠与工程师实物样本采集</text>
</svg>'''

with open('assets/img/ui/no-photo.svg', 'w', encoding='utf-8') as f:
    f.write(svg_content)

print("Created assets/img/ui/no-photo.svg")
