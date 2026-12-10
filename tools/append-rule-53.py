# -*- coding: utf-8 -*-

rule_53 = """| **53** | 硬件出海众筹自查防线与极速区域导航（Crowdfunding Readiness & Regional Jumper） | 1. **出海众筹与跨国电商硬件避坑自查清单**：在 `content/pages/en/retrofit.md` 建立 Kickstarter / Indiegogo / Amazon 出海产品经理必查的 6 大机械失效根因与设计方案（ANSI 死锁卡阻、欧标无离合器闭锁、尾轴厚度公差、多点锁预紧力矩、单动作紧急逃生安规、日本捏合防盗旋钮）；<br>2. **10 秒极速区域选型跳转栏（10-Second Regional Jumper）**：在英文识别向导（`identify.md`）顶部增设美、德、英、日、澳、新 6 大核心出海国家锁族直通芯片，大幅缩短海外用户决策链条；<br>3. **测试防线守护**：全站 229 页保持 100% 格式无错、链接闭环与零中文字符泄漏。 | `content/pages/en/retrofit.md`, `content/pages/en/identify.md`, `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md` |"""

with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'r', encoding='utf-8') as f:
    text = f.read()

if '| **53** |' not in text:
    text = text.strip() + '\n' + rule_53 + '\n'
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w', encoding='utf-8') as f:
        f.write(text)
    print('Rule 53 added to docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md!')
else:
    print('Rule 53 already exists.')
