with open("_site/zh/index.html", "r", encoding="utf-8") as f:
    zh = f.read()

keywords_zh = [
    ("1. 导航 (Nav)", "site-header"),
    ("2. 主视觉H1 (Hero H1)", "全球机械门锁识别、后装兼容性分析与智能锁工程设计平台"),
    ("2. 任务链 (Task Chain)", "hero-task-chain"),
    ("3. 三类任务入口 (Task Portal)", "你来 GlobalLockSummary 想完成什么任务？"),
    ("3. 01安装人员 (Installer)", "01 · 门锁识别与安装人员"),
    ("3. 02机械工程师 (Mechanical)", "02 · 智能锁产品与机械工程师"),
    ("3. 03技术决策 (Researcher)", "03 · 技术研究与产品决策人员"),
    ("4. 搜索框 (Search Bar)", "home-search-bar"),
    ("5. 七步流程 (7-Step Flow)", "home-engineer-flow"),
    ("6. 全球锁型库8板块 (Catalog Grid)", "gallery-portal-section"),
    ("7. 竞品研究精选 (Competitor Spotlight)", "竞品研究精选"),
    ("7. 实物图卡片-SwitchBot", "SwitchBot Lock Pro"),
    ("7. 实物图卡片-Nuki Ultra", "Nuki Smart Lock Ultra"),
    ("7. 全部竞品按钮", "查看全部 12 款主流竞品深度评测与规格对比"),
    ("8. 数据与来源四档 (Confidence Tiers)", "数据置信度四档规范"),
    ("9. 页脚CC BY 4.0 (License)", "CC BY 4.0"),
    ("9. 工程师反馈入口 (Feedback)", "feedback")
]

print("=== Checking ZH Homepage Element Presence ===")
for name, kw in keywords_zh:
    status = "PASS (Present)" if kw in zh else "FAIL (Missing)"
    print(f"| {name} | {status} |")

with open("_site/en/index.html", "r", encoding="utf-8") as f:
    en = f.read()

keywords_en = [
    ("1. Nav", "site-header"),
    ("2. Hero H1", "Global Mechanical Lock Identification, Retrofit Compatibility & Smart Lock Engineering Platform"),
    ("2. Task Chain", "hero-task-chain"),
    ("3. Three Tasks", "What do you want to accomplish at GlobalLockSummary?"),
    ("3. 01 Installer", "01 · Installer / Locksmith / Field Technician"),
    ("3. 02 R&D", "02 · Product Manager / Mechanical Engineer / R&D"),
    ("3. 03 Strategy", "03 · Researcher / Product Strategist / Sourcing"),
    ("4. Search bar", "home-search-bar"),
    ("5. Seven steps", "home-engineer-flow"),
    ("6. Catalog 8 blocks", "gallery-portal-section"),
    ("7. Competitors", "Featured Competitor Benchmarks"),
    ("7. SwitchBot", "SwitchBot Lock Pro"),
    ("7. Nuki Ultra", "Nuki Smart Lock Ultra"),
    ("7. All comp button", "View All 12 Retrofit Smart Lock Benchmarks"),
    ("8. Four tiers", "Four-Tier Data Confidence Architecture"),
    ("9. Footer CC BY 4.0", "CC BY 4.0"),
    ("9. Feedback", "feedback")
]

print("\n=== Checking EN Homepage Element Presence ===")
for name, kw in keywords_en:
    status = "PASS (Present)" if kw in en else "FAIL (Missing)"
    print(f"| {name} | {status} |")
