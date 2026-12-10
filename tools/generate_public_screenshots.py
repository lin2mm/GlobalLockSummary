import shutil, os

# Copy screenshots from docs/screenshots to assets/img/screenshots
src_dir = 'docs/screenshots'
dst_dir = 'assets/img/screenshots'
os.makedirs(dst_dir, exist_ok=True)

for f in ['euro-overview-desktop.png', 'euro-overview-mobile.png']:
    src = os.path.join(src_dir, f)
    dst = os.path.join(dst_dir, f)
    if os.path.exists(src):
        shutil.copy(src, dst)
        print(f"Copied {src} -> {dst}")
    else:
        print(f"Missing {src}")
