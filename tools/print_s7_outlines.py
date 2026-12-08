import re

def print_headings(html_path):
    with open(html_path, "r", encoding="utf-8") as f:
        html = f.read()
    
    # match all h1, h2, h3
    matches = re.findall(r'<(h[1-3])\b[^>]*>(.*?)</\1>', html, re.DOTALL | re.IGNORECASE)
    print(f"=== {html_path} Headings Outline ===")
    for tag, content in matches:
        clean = re.sub(r'<[^>]+>', '', content).strip()
        clean = re.sub(r'\s+', ' ', clean)
        print(f"  {tag.upper()}: {clean}")

print_headings("_site/zh/index.html")
print()
print_headings("_site/en/index.html")
