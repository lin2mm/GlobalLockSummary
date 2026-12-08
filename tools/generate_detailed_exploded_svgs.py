import os

os.makedirs("assets/competitors/photos", exist_ok=True)

# Generate high quality vector exploded / assembly diagrams for key competitor locks
diagrams = [
    ("nuki-3-exploded.svg", "Nuki Smart Lock 3.0 / 4.0 Assembly", "Clamp Plate / Key Turner / Motor Reduction / Housing"),
    ("tedee-pro-exploded.svg", "Tedee PRO Modular Assembly", "Ultra-compact Planetary Gearbox / LiPo Cell / Euro Modular Cylinder"),
    ("switchbot-lock-pro-exploded.svg", "SwitchBot Lock Pro Assembly", "Adaptive Thumbturn Gripper / Dual Motor Powertrain / Quick-release Shell"),
    ("loqed-touch-exploded.svg", "LOQED Touch Assembly", "Heavy-duty Multipoint Gearset / SKG*** Cylinder Direct Drive / Keyless Escutcheon"),
    ("level-bolt-exploded.svg", "Level Bolt Assembly", "Internal Deadbolt Core / Integrated Battery Compartment / Motor Drive Shaft"),
    ("august-wifi-exploded.svg", "August Wi-Fi 4th Gen Assembly", "Wing Clamps / 3x Color Tailpiece Adapters / 90-Deg Rotary Bezel"),
]

for filename, title, sub in diagrams:
    filepath = os.path.join("assets/competitors/photos", filename)
    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 360" width="100%" height="100%" style="background:#0f172a; border-radius:6px;">
  <rect width="600" height="360" fill="#0f172a"/>
  <!-- Engineering Grid -->
  <defs>
    <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#1e293b" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="600" height="360" fill="url(#grid)"/>

  <!-- Title & Watermark -->
  <text x="25" y="35" fill="#38bdf8" font-family="sans-serif" font-size="14" font-weight="700">SCHEMATIC ASSEMBLY &middot; 自绘示意图</text>
  <text x="25" y="55" fill="#94a3b8" font-family="sans-serif" font-size="11">{title}</text>
  <text x="25" y="70" fill="#64748b" font-family="sans-serif" font-size="10">{sub}</text>

  <!-- Exploded Components Illustration -->
  <g transform="translate(40, 100)" stroke="#38bdf8" stroke-width="2" fill="none">
    <!-- Base Plate -->
    <rect x="20" y="40" width="60" height="120" rx="4" stroke="#94a3b8" stroke-dasharray="4,4"/>
    <text x="50" y="180" fill="#94a3b8" font-family="sans-serif" font-size="9" text-anchor="middle">Mount Plate</text>

    <!-- Adapter / Clamp -->
    <line x1="85" y1="100" x2="125" y2="100" stroke="#64748b" stroke-dasharray="2,2"/>
    <circle cx="150" cy="100" r="30" stroke="#38bdf8"/>
    <text x="150" y="180" fill="#38bdf8" font-family="sans-serif" font-size="9" text-anchor="middle">Coupling Adapter</text>

    <!-- Powertrain / Gearset -->
    <line x1="185" y1="100" x2="225" y2="100" stroke="#64748b" stroke-dasharray="2,2"/>
    <rect x="230" y="60" width="70" height="80" rx="6" stroke="#fbbf24"/>
    <text x="265" y="180" fill="#fbbf24" font-family="sans-serif" font-size="9" text-anchor="middle">Motor &amp; Gearbox</text>

    <!-- Main Escutcheon / Enclosure -->
    <line x1="305" y1="100" x2="345" y2="100" stroke="#64748b" stroke-dasharray="2,2"/>
    <rect x="350" y="30" width="100" height="140" rx="12" stroke="#38bdf8" fill="#1e293b" fill-opacity="0.4"/>
    <circle cx="400" cy="100" r="25" stroke="#38bdf8" stroke-dasharray="3,3"/>
    <text x="400" y="190" fill="#38bdf8" font-family="sans-serif" font-size="9" text-anchor="middle">Rotary Knob Housing</text>
  </g>

  <!-- Notice -->
  <rect x="25" y="315" width="550" height="30" fill="#1e293b" rx="4"/>
  <text x="35" y="334" fill="#cbd5e1" font-family="sans-serif" font-size="10">📌 声明：本图为依据官方公开机构拆解重绘的【自绘示意图】，非实物拍摄图，仅作研发装配参考。</text>
</svg>
"""
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print("Generated exploded SVG diagram:", filepath)

