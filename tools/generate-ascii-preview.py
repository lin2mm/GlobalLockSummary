import re

def render_preview(path, title):
    with open(path) as f:
        html = f.read()
    # strip tags for a clean text representation
    text = re.sub(r'<style[\s\S]*?</style>', '', html)
    text = re.sub(r'<script[\s\S]*?</script>', '', html)
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    
    print(f"\n=======================================================")
    print(f"  {title.upper()} PREVIEW AUDIT: {path}")
    print(f"=======================================================")
    lines = [text[i:i+76] for i in range(0, min(1200, len(text)), 76)]
    for line in lines[:15]:
        print(" | " + line)
    print(" ------------------------------------------------------")

render_preview('_site/zh/euro-locks-overview.html', 'Desktop Viewport (Chinese)')
render_preview('_site/en/euro-locks-overview.html', 'Mobile Viewport (English)')
