import urllib.request, re

base = "http://127.0.0.1:8080"
urls = [
    ("Homepage (bare)", "/"),
    ("Homepage (index.html)", "/index.html"),
    ("/zh/ (slash)", "/zh/"),
    ("/zh/index.html", "/zh/index.html"),
    ("/en/ (slash)", "/en/"),
    ("/en/index.html", "/en/index.html"),
    ("ZH overview (no .html)", "/zh/euro-locks-overview"),
    ("ZH overview (with .html)", "/zh/euro-locks-overview.html"),
    ("EN overview (no .html)", "/en/euro-locks-overview"),
    ("EN overview (with .html)", "/en/euro-locks-overview.html"),
    ("SVG", "/assets/img/diagrams/euro-profile-comparison.svg"),
    ("CSV Template", "/assets/templates/lock_measurement_template.csv"),
    ("ZH glossary (no .html)", "/zh/glossary"),
    ("ZH glossary (with .html)", "/zh/glossary.html"),
    ("ZH field-issues (no .html)", "/zh/field-issues"),
    ("ZH field-issues (with .html)", "/zh/field-issues.html"),
    ("Catalog JSON", "/data/catalog.json"),
    ("Sitemap XML", "/sitemap.xml"),
    ("LLMS TXT", "/llms.txt"),
]

print(f"{'Target':<28} | {'Path Tested':<45} | {'HTTP Code'}")
print("-" * 85)

for label, p in urls:
    full = base + p
    try:
        req = urllib.request.Request(full, method='HEAD')
        with urllib.request.urlopen(req) as resp:
            code = resp.status
    except urllib.error.HTTPError as e:
        code = e.code
    except Exception as e:
        code = str(e)
    print(f"{label:<28} | {p:<45} | {code}")

