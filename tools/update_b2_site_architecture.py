with open("content/pages/zh/site-architecture.md", "r", encoding="utf-8") as f:
    zh = f.read()

zh = zh.replace("阶段 1 · 认我的锁", "步骤 1 · 认锁型")
zh = zh.replace("阶段 3 · 转接件设计", "步骤 4 · 造转接")
zh = zh.replace("阶段 0 · 看竞品", "步骤 0 · 看竞品")
zh = zh.replace("阶段 5/6 · 装机测试", "步骤 5/6 · 实装测试")
zh = zh.replace("41 项真实门态工单、现场木工凿孔开槽实态与下沉阻力测试", "41 项现场避坑记录(来源待核)")
zh = zh.replace("智能门锁后装研发 7 步标准闭环路径", "智能门锁后装研发步骤 0–6 闭环路径")

with open("content/pages/zh/site-architecture.md", "w", encoding="utf-8") as f:
    f.write(zh)

with open("content/pages/en/site-architecture.md", "r", encoding="utf-8") as f:
    en = f.read()

en = en.replace("Step 3 · Design Retrofit", "Step 4 · Fabricate Adapters")
en = en.replace("41 authentic installation cases, jobsite chiseling & door sag checks", "41 field pitfall records (source pending verification)")
en = en.replace("The 7-Step Retrofit Engineering Lifecycle", "The Retrofit Engineering Steps 0–6 Lifecycle")

with open("content/pages/en/site-architecture.md", "w", encoding="utf-8") as f:
    f.write(en)

print("Updated site-architecture.md for zh and en")
