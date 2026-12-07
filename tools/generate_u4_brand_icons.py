import os

# SwitchBot SVG icon
switchbot_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%">
  <rect width="100" height="100" rx="20" fill="#dc2626"/>
  <rect x="25" y="25" width="50" height="50" rx="12" fill="#ffffff"/>
  <circle cx="50" cy="50" r="14" fill="#dc2626"/>
  <circle cx="50" cy="50" r="6" fill="#ffffff"/>
</svg>"""

# LOQED SVG icon
loqed_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%">
  <rect width="100" height="100" rx="20" fill="#0f172a"/>
  <circle cx="50" cy="50" r="30" stroke="#38bdf8" stroke-width="8" fill="none"/>
  <rect x="44" y="44" width="12" height="24" rx="4" fill="#38bdf8"/>
</svg>"""

# Level SVG icon
level_svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100%" height="100%">
  <rect width="100" height="100" rx="20" fill="#22c55e"/>
  <line x1="20" y1="50" x2="80" y2="50" stroke="#ffffff" stroke-width="8" stroke-linecap="round"/>
  <circle cx="50" cy="50" r="10" fill="#ffffff"/>
</svg>"""

with open('assets/img/brands/switchbot.svg', 'w', encoding='utf-8') as f:
    f.write(switchbot_svg)
with open('assets/img/brands/loqed.svg', 'w', encoding='utf-8') as f:
    f.write(loqed_svg)
with open('assets/img/brands/level.svg', 'w', encoding='utf-8') as f:
    f.write(level_svg)

print("Generated brand icons for SwitchBot, LOQED, and Level!")
