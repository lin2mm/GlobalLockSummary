# Update memory Rule 16
with open("docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md", "r", encoding="utf-8") as f:
    c = f.read()

rule_16_new = """| **16** | 行业术语标准化与面向访客文案规范 (Terminology Standard) | 1. **C 端访客页面**：主要使用「免换锁 / 租客无损加装」（英文：`Keep Your Existing Lock / Renter-friendly, non-destructive install`）；<br>2. **专业工程与研发页面**：保留「后装智能锁（`Retrofit Smart Lock`）」；<br>3. **半换锁架构严格区隔**：需要更换锁芯的产品（如 Nuki Smart Lock Ultra）不得标为“免换锁”，一律标注为「需换锁芯 / 半换锁」（`Semi-replacement / Dedicated Cylinder`）。 | `content/i18n/terms.json`, 全站页面与词汇表 |"""

c = c.replace("| **16** | 行业术语标准化与命名规范定论 | 1. 专业工程/研发/官网菜单场景：统一使用「后装智能锁」（英文 `Retrofit Smart Lock`），工整严谨符合工业体系；<br>2. C 端营销/租客宣传场景：统一采用副标题修饰「免换锁 / 租客无损加装」，直击用户痛点。 | 全站词汇表、导航与文档 |", rule_16_new)

with open("docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md", "w", encoding="utf-8") as f:
    f.write(c)

print("Updated Rule 16 terminology in docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md")
