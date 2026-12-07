with open('docs/00_SESSION_AND_WORKSPACE_MASTER_INDEX.md') as f:
    text = f.read()

entry = """
### Milestone: European Locks Literature-Based Correction & Verification (2026-09-18)
- **严格基于文献修正尺寸与图纸**：
  - 欧标圆柱截面 17×33×10 mm（ABLOY 数据表，经 Seam 转述）；
  - 瑞士圆柱 Ø22 mm（ASSA ABLOY 图纸，具体工程含义待核）；
  - 英国椭圆 18×32 mm 明确标注“UNION 2×1/2×8 经销商资料示例，非通用”；
  - 北欧五金截面因无权威标准图纸已彻底删除，改为 SimonsVoss 3061（旋钮 Ø30mm，外 41.3mm，内 31.9mm）与 SALTO DLok Scandinavian（60×61mm）；
  - 自绘 SVG 修正为“按文献给出的截面尺寸绘制的示意图”，并为每个截面标注尺寸来源与可信度；
- **智能锁整机尺寸与扭矩回归 Tedee 2022 历史厂商资料**：
  - 高：Danalock Ø59、Nuki 110、Tedee Ø45、Yale Linus 150 mm；宽 59、60、45、58 mm；深 68、60、55、58 mm；
  - 扭矩严格表述为“四款都达到 1.2 N·m，Tedee 称可达 1.5 N·m”；彻底清除无来源扭矩与尺寸；
  - 欧标四款均兼容（Nuki 与 Yale 仅在具备“紧急功能”时可不用转接器）；北欧四款均有产品版本或转接器；美标仅 Danalock 产品版本；
- **扣盒深度与安规逃生标准边界明确**：
  - 美标 ANSI 配套监测扣（SDC MS 系列）标明仅厂商参考，不适用于欧洲；欧洲扣盒深度标“未获取，必须现场实测”，互链 C2 倒角工规；
  - EN 179 对应熟悉用户的紧急出口装置（防惊慌对应 EN 1125，待核分类）；EN 1303 与 DIN 18252 应急离合条款无正文时标“待核”；防火逃生统一提示“必须保留经认证的、可机械开启的逃生通道，改装前须取得门系统方批准”；
- **外部可发现性与索引闭环**：
  - 欧洲单页写入首页 /zh/categories/europe5.html 导航入口；
  - 写入 `sitemap.xml`、`llms.txt` 与 `data/catalog.json#pagesIndex`；
- **编制复核清单**：
  - 新增 `docs/11_UNVERIFIED_ITEMS_AND_FIELD_PENDING_LIST.md` 供人工持续跟进复核。
"""

with open('docs/00_SESSION_AND_WORKSPACE_MASTER_INDEX.md', 'a') as f:
    f.write(entry)
print("Master index updated.")
