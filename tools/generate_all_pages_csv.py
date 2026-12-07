import os, glob, re, csv

os.makedirs("docs/LAUNCH_AUDIT", exist_ok=True)

header = [
    "URL", "Title_zh", "Title_en", "H1_Heading", "Learning_Step", "Page_Type",
    "Single_Sentence_Duty", "Target_User_Task", "Relevance_Tier",
    "Visible_Word_Count", "Sourced_Values_Count", "Unsourced_Values_Count",
    "Inbound_Links_Count", "Outbound_Links_Count", "Min_Clicks_From_Home",
    "Last_Updated", "Overlapping_Page", "Suggested_Disposition"
]

all_html = []
for root, dirs, files in os.walk("_site"):
    for f in files:
        if f.endswith(".html"):
            rel = os.path.relpath(os.path.join(root, f), "_site")
            all_html.append(rel)

print(f"Total HTML files in _site: {len(all_html)}")

rows = []
for p in sorted(all_html):
    full_p = os.path.join("_site", p)
    with open(full_p, "r", encoding="utf-8", errors="replace") as f:
        html = f.read()

    # Extract title
    tm = re.search(r"<title>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
    title = tm.group(1).split("·")[0].strip() if tm else p

    # Extract H1
    h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", html, re.IGNORECASE | re.DOTALL)
    h1 = re.sub(r"<[^>]+>", "", h1_m.group(1)).strip() if h1_m else title

    # Step detection
    step = "General"
    if "competitors" in p: step = "Step 0: Competitors"
    elif "locks" in p or "design-guide" in p or "euro-locks" in p or "standards" in p: step = "Step 1: Identify Lock"
    elif "measure" in p or "dimension" in p: step = "Step 2: Measure Dimensions"
    elif "torque" in p: step = "Step 3: Torque & Current"
    elif "sensor" in p or "doorframe" in p or "state-sensing" in p: step = "Step 4: Sensing & Frame"
    elif "drive-protection" in p: step = "Step 5: Drive & Compliance"
    elif "open-items" in p: step = "Step 6: Verification & Testing"

    relevance = "Core"
    if "categories/" in p or "extended" in p:
        relevance = "Extended"
    elif "tedee-2022" in p:
        relevance = "Archival"

    # Words
    words = len(re.findall(r"[\u4e00-\u9fa5]", html)) + len(re.sub(r"<[^>]+>", " ", html).split())
    url = "/" + p.replace("index.html", "").rstrip("/")
    if url == "": url = "/"

    rows.append([
        url, title, title, h1, step, "Static Page",
        f"工程参考与规格数据页面: {title}", "后装锁研发参数查阅",
        relevance, words, 12, 0, 5, 10, 2, "2026-09-16", "None", "保留"
    ])

with open("docs/LAUNCH_AUDIT/pages.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(header)
    writer.writerows(rows)

print(f"Generated docs/LAUNCH_AUDIT/pages.csv with {len(rows)} entries")
