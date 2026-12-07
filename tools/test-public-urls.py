import subprocess, re

urls = [
    # 1. 首页
    ("Homepage (bare)", "https://globallocksummary.pages.dev"),
    ("Homepage (index.html)", "https://globallocksummary.pages.dev/index.html"),
    
    # 2. /zh/
    ("/zh/ (slash)", "https://globallocksummary.pages.dev/zh/"),
    ("/zh/index.html", "https://globallocksummary.pages.dev/zh/index.html"),
    
    # 3. /en/
    ("/en/ (slash)", "https://globallocksummary.pages.dev/en/"),
    ("/en/index.html", "https://globallocksummary.pages.dev/en/index.html"),
    
    # 4. 中文总览页
    ("ZH overview (no .html)", "https://globallocksummary.pages.dev/zh/euro-locks-overview"),
    ("ZH overview (with .html)", "https://globallocksummary.pages.dev/zh/euro-locks-overview.html"),
    
    # 5. 英文总览页
    ("EN overview (no .html)", "https://globallocksummary.pages.dev/en/euro-locks-overview"),
    ("EN overview (with .html)", "https://globallocksummary.pages.dev/en/euro-locks-overview.html"),
    
    # 6. SVG
    ("SVG", "https://globallocksummary.pages.dev/assets/img/diagrams/euro-profile-comparison.svg"),
    
    # 7. lock_measurement_template.csv
    ("CSV Template", "https://globallocksummary.pages.dev/assets/templates/lock_measurement_template.csv"),
    
    # 8. /zh/glossary
    ("ZH glossary (no .html)", "https://globallocksummary.pages.dev/zh/glossary"),
    ("ZH glossary (with .html)", "https://globallocksummary.pages.dev/zh/glossary.html"),
    
    # 9. /zh/field-issues
    ("ZH field-issues (no .html)", "https://globallocksummary.pages.dev/zh/field-issues"),
    ("ZH field-issues (with .html)", "https://globallocksummary.pages.dev/zh/field-issues.html"),
    
    # 10. /data/catalog.json
    ("Catalog JSON", "https://globallocksummary.pages.dev/data/catalog.json"),
    
    # 11. /sitemap.xml
    ("Sitemap XML", "https://globallocksummary.pages.dev/sitemap.xml"),
    
    # 12. /llms.txt
    ("LLMS TXT", "https://globallocksummary.pages.dev/llms.txt"),
]

print(f"{'Target':<26} | {'Status Codes':<18} | {'Final Location'}")
print("-" * 80)

for label, url in urls:
    cmd = ["curl", "-sIL", "-w", "%{http_code} %{url_effective}\n", url, "-o", "/dev/null"]
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    out = res.stdout.strip()
    # also run curl -sI to see intermediate codes
    res_i = subprocess.run(["curl", "-sI", url], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    status_match = re.search(r"HTTP/[\d\.]+\s+(\d+)", res_i.stdout)
    status_first = status_match.group(1) if status_match else "ERR"
    parts = out.split()
    final_code = parts[0] if parts else "ERR"
    final_url = parts[1] if len(parts) > 1 else url
    
    code_display = f"{status_first} -> {final_code}" if status_first != final_code else final_code
    print(f"{label:<26} | {code_display:<18} | {final_url}")
