import math

def parse_hex(hex_str):
    hex_str = hex_str.lstrip('#')
    if len(hex_str) == 3:
        hex_str = ''.join([c*2 for c in hex_str])
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4))

def srgb_to_luminance(r, g, b):
    def channel(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)

def contrast_ratio(hex1, hex2):
    lum1 = srgb_to_luminance(*parse_hex(hex1))
    lum2 = srgb_to_luminance(*parse_hex(hex2))
    l1, l2 = max(lum1, lum2), min(lum1, lum2)
    return (l1 + 0.05) / (l2 + 0.05)

pairs = [
    ("Page Body Text", "#0f172a", "#ffffff"),
    ("Muted Text", "#475569", "#ffffff"),
    ("Primary Brand Link", "#1d4ed8", "#ffffff"),
    ("Primary Brand Hover", "#0B1D47", "#ffffff"),
    ("Verified Status Badge", "#166534", "#dcfce7"),
    ("Pending Status Badge", "#854d0e", "#fef9c3"),
    ("Risk Status Badge", "#991b1b", "#fee2e2"),
    ("Unavailable Badge", "#334155", "#e2e8f0"),
    ("Loop Step 1 Core", "#1d4ed8", "#ffffff"),
    ("Loop Step 2 Core", "#1e40af", "#ffffff"),
    ("Loop Step 3 Core", "#1e3a8a", "#ffffff"),
]

print("=== WCAG Contrast Ratio Audit Results ===")
print("| 颜色用途 / 元素 | 前景色 | 背景色 | 测定对比度 | WCAG AA 达标判定 |")
print("| :--- | :---: | :---: | :---: | :---: |")
for name, fg, bg in pairs:
    ratio = contrast_ratio(fg, bg)
    passed = "PASS (≥4.5:1)" if ratio >= 4.5 else ("PASS Large (≥3.0:1)" if ratio >= 3.0 else "FAIL")
    print(f"| {name} | `{fg}` | `{bg}` | **{ratio:.2f}:1** | {passed} |")

