with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md') as f:
    text = f.read()

# Let's replace Rule 60 in text with updated rigor
target = "## Rule 60: 欧洲门锁统计与图片总览工程规约 (European Locks Overview & Metric Integrity)"
idx = text.find(target)
if idx != -1:
    text_before = text[:idx]
    new_rule_60 = """## Rule 60: 欧洲门锁统计与图片总览工程规约 (European Locks Overview & Metric Integrity)
- **多层物理架构解构严禁交叉相乘**：必须严格将欧洲锁具解构为「锁芯层 (Cylinder)」、「锁体层 (Mortise Case)」、「扣盒层 (Strike Box)」三层。
  - 欧标圆柱截面 17×33×10 mm（ABLOY 数据表，经 Seam 转述，67.32% 为 2024 年欧洲圆柱锁细分市场份额，非门数量）；
  - 英国椭圆 18×32 mm 为 UNION 2×1/2×8 经销商资料半芯示例，总长 40 或 44.5 mm，标“示例，非通用”（约 35% 为 2023 细分市场份额）；
  - 瑞士圆柱 Ø22 mm 来源 ASSA ABLOY 图纸（具体含义待核）；
  - 北欧五金截面无权威标准图纸，不画截面示意，仅记录 SimonsVoss 3061（旋钮 Ø30mm，外 41.3mm，内 31.9mm）与 SALTO DLok Scandinavian（60×61mm）；
  - 缺乏装配台数统计时，一律写“数据不足”，不同机构不同年份细分数字绝对严禁相乘。
- **免换锁适配优先级 vs 存量台数排名**：二者严格解耦并列展示。优先级评估免换锁加装改造成本（P0-P3/不可装），排名反映建筑存量比例。
- **自绘示意图严禁自称实测 CAD**：必须明确标注“按文献给出的截面尺寸绘制的示意图”，并为每个截面标注尺寸来源与可信度；无来源的不画并标“待核”。
- **智能锁整机尺寸与兼容矩阵完全回归文献**：严格依据 Tedee 2022 年对比文章（厂商文章，数据日期 2022-03-17，标“历史厂商资料”）：
  - 高：Danalock Ø59、Nuki 110、Tedee Ø45、Yale Linus 150 mm；宽 59、60、45、58 mm；深 68、60、55、58 mm；
  - 扭矩严格表述为：四款都达到 1.2 N·m，Tedee 称可达 1.5 N·m；彻底删除一切无来源派生扭矩与尺寸；
  - 兼容：欧标四款均可（Nuki / Yale 仅在具备“紧急功能”时可不用转接器）；北欧四款均有产品版本或转接器；瑞士 Nuki 产品版本、Tedee 转接器或替换圆柱；英国椭圆 Nuki 产品版本、Tedee 转接器；美标仅 Danalock 产品版本。
- **扣盒深度与防火逃生标准界限**：
  - 美标 ANSI 配套监测扣（SDC MS 系列 1¼~1½ 英寸）仅厂商参考，不适用于欧洲；欧洲扣盒标“未获取，必须现场实测”；互链 C2 倒角规程；
  - EN 179 对应熟悉用户的紧急出口装置（防惊慌对应 EN 1125，待核分类）；EN 1303 与 DIN 18252 应急离合条款无正文时标“待核”；防火逃生统一提示“必须保留经认证的、可机械开启的逃生通道，改装前须取得门系统方批准”。
- **全站构建级图片存在性守卫**：在 `build.mjs` 中接入 Image Asset Verification Guard，全站扫描 HTML 内所有本地 `<img src>` 路径，缺图立即阻断构建。
"""
    with open('docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md', 'w') as f:
        f.write(text_before + new_rule_60)
    print("Updated Rule 60 in docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md")
