# Generate responsive, styled silhouette SVG icons for Nuki, Danalock, Tedee, Yale, August
icons = {
    "nuki": {
        "title": "Nuki Smart Lock Silhouette",
        "desc": "Geometric circular thumbturn with prominent LED ring mounted on a square battery base",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="48" height="48" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <title>Nuki Silhouette</title>
  <desc>Circular knob atop square housing</desc>
  <rect x="12" y="24" width="40" height="34" rx="4" fill="#0f172a" stroke="#334155"/>
  <circle cx="32" cy="22" r="14" fill="#1e293b" stroke="#38bdf8" stroke-width="2.5"/>
  <circle cx="32" cy="22" r="7" fill="#0f172a" stroke="#cbd5e1" stroke-width="1.5"/>
</svg>"""
    },
    "tedee": {
        "title": "Tedee Smart Lock Silhouette",
        "desc": "Ultra-compact cylindrical aluminum motorized knob with tactile button",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="48" height="48" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <title>Tedee Silhouette</title>
  <desc>Ultra-compact minimalist cylinder</desc>
  <circle cx="32" cy="32" r="22" fill="#0f172a" stroke="#38bdf8" stroke-width="2"/>
  <circle cx="32" cy="32" r="14" fill="#1e293b" stroke="#94a3b8" stroke-width="1.5"/>
  <circle cx="32" cy="32" r="5" fill="#38bdf8"/>
</svg>"""
    },
    "danalock": {
        "title": "Danalock V3 Silhouette",
        "desc": "Classic Scandinavian round rose deadbolt actuator with three tactile finger indents",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="48" height="48" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <title>Danalock Silhouette</title>
  <desc>Round lock actuator with three notches</desc>
  <circle cx="32" cy="32" r="23" fill="#0f172a" stroke="#334155" stroke-width="2"/>
  <circle cx="32" cy="32" r="16" fill="#1e293b" stroke="#cbd5e1" stroke-width="1.5"/>
  <!-- 3 notches -->
  <line x1="32" y1="16" x2="32" y2="22" stroke="#38bdf8" stroke-width="2"/>
  <line x1="18" y1="40" x2="23" y2="37" stroke="#38bdf8" stroke-width="2"/>
  <line x1="46" y1="40" x2="41" y2="37" stroke="#38bdf8" stroke-width="2"/>
</svg>"""
    },
    "yale": {
        "title": "Yale Linus Silhouette",
        "desc": "Elongated Scandinavian pill-shaped cast chassis with rotating lower dial",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="48" height="48" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <title>Yale Linus Silhouette</title>
  <desc>Elongated oval pill shape with lower knob</desc>
  <rect x="18" y="8" width="28" height="48" rx="14" fill="#0f172a" stroke="#334155" stroke-width="2"/>
  <circle cx="32" cy="40" r="9" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
  <circle cx="32" cy="18" r="4" fill="#475569"/>
</svg>"""
    },
    "august": {
        "title": "August Smart Lock Silhouette",
        "desc": "Distinctive large cylindrical knurled body with single indicator blade",
        "svg": """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="48" height="48" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <title>August Silhouette</title>
  <desc>Large knurled cylindrical deadbolt actuator</desc>
  <circle cx="32" cy="32" r="24" fill="#0f172a" stroke="#334155" stroke-width="2" stroke-dasharray="2 2"/>
  <circle cx="32" cy="32" r="18" fill="#1e293b" stroke="#38bdf8" stroke-width="2"/>
  <line x1="32" y1="18" x2="32" y2="32" stroke="#38bdf8" stroke-width="3" stroke-linecap="round"/>
</svg>"""
    }
}

for name, data in icons.items():
    with open(f'assets/img/brands/{name}.svg', 'w', encoding='utf-8') as fp:
        fp.write(data['svg'])
    print(f"Created assets/img/brands/{name}.svg")

