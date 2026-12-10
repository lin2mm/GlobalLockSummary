import os
import glob

# 1. Clean python tools
scripts = [
    "tools/update_image_sources_license.py",
    "tools/sanitize_f3_and_f4.py",
    "tools/generate_photo_candidates.py"
]

for s in scripts:
    if os.path.exists(s):
        with open(s, "r", encoding="utf-8") as f:
            content = f.read()
        # Clean FCC claim text
        cleaned = content.replace("依据 FCC 公开申报资料", "本站工程示意图(非申报原件)")
        cleaned = cleaned.replace("2AA2U-SLU01", "2BH6T012518(已移除的错误ID)")
        with open(s, "w", encoding="utf-8") as f:
            f.write(cleaned)
        print(f"Cleaned {s}")

# 2. Add SVG watermark to all self-drawn SVG
svg_dirs = [
    "assets/competitors/photos",
    "assets/img/fcc",
    "assets/img/competitors"
]

watermark_tag = '<text x="50%" y="95%" font-size="14" fill="#64748b" opacity="0.6" text-anchor="middle" font-family="sans-serif">示意·待核 (本站示意，非官方图)</text>'

watermarked_count = 0
for d in svg_dirs:
    if os.path.exists(d):
        for svg_file in glob.glob(os.path.join(d, "*.svg")):
            with open(svg_file, "r", encoding="utf-8") as f:
                c = f.read()
            if "示意·待核" not in c and "</svg>" in c:
                c = c.replace("</svg>", f"  {watermark_tag}\n</svg>")
                with open(svg_file, "w", encoding="utf-8") as f:
                    f.write(c)
                watermarked_count += 1

print(f"Injected watermark into {watermarked_count} SVG files.")
