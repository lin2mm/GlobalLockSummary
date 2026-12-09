# docs/image-sources.md: 内部图片素材溯源与一致性审计记录

本文档为 GlobalLockSummary 平台内部图片素材审计记录，记录全站所有临时引用图片之来源、技术规格、授权状态与一致性判断。

---

## 一、图片素材溯源审计清单

### 1. 图片 IMG-ENTRY-01 (现场入口卡)
- **图片编号**：IMG-ENTRY-01
- **本地文件名**：`entry-field.webp` (带 `entry-field.jpg` 回退)
- **使用位置**：首页三个任务入口之“现场 · 我眼前的这把锁”入口卡上方
- **搜索工具名称**：Brave Image Search (via image_search tool)
- **搜索查询词**：`person photographing door lock with smartphone`
- **工具返回的原始页面 URL**：`https://www.guidingtech.com/best-smart-door-locks-with-camera/`
- **工具返回的图片直链**：`https://www.guidingtech.com/wp-content/uploads/Door-lock-with-camera-5.jpg`
- **作者**：未知 (工具未提供)
- **保存路径**：`assets/images/temp-unlicensed/entry-field.webp` (及 `.jpg`)
- **像素尺寸**：800 × 549 px
- **文件体积**：WebP 96,982 字节 (~95 KB) / JPG 115,828 字节
- **SHA256 (WebP)**：`56435ee47688720f0443cd66c456110b4dcbb15f3c6d5e7f3f16414255662da3`
- **SHA256 (JPG)**：`baa6977cc9cafbe1cb562479688041df0265d4f36272a0d05e6775c22c78a8e1`
- **视觉核对**：实际核对画面内容，为真实用户手持智能手机近距离拍摄机械门锁拉手与把手区域，无任何图库水印，画面自然真实，门锁处于视觉焦点。
- **授权状态**：待处理 (未核查)
- **替换状态**：待授权素材替换

### 2. 图片 IMG-ENTRY-02 (产品入口卡)
- **图片编号**：IMG-ENTRY-02
- **本地文件名**：`entry-product.webp` (带 `entry-product.jpg` 回退)
- **使用位置**：首页三个任务入口之“产品 · 我要研发一款智能锁”入口卡上方
- **搜索工具名称**：Brave Image Search (via image_search tool)
- **搜索查询词**：`euro profile cylinder lock exploded view diagram`
- **工具返回的原始页面 URL**：`https://tradedoorhandles.co.uk/blogs/news/how-to-measure-replace-euro-profile-cylinders`
- **工具返回的图片直链**：`https://cdn.shopify.com/s/files/1/0802/0400/5674/files/euro-cylinder-and-turn.png`
- **作者**：Trade Door Handles (UK)
- **保存路径**：`assets/images/temp-unlicensed/entry-product.webp` (及 `.jpg`)
- **像素尺寸**：800 × 566 px
- **文件体积**：WebP 9,032 字节 (~9 KB) / JPG 43,968 字节
- **SHA256 (WebP)**：`2cac7c4cdab3dd6a9cdb968876b09a5d104ecfec7555035e56d349b55f236554`
- **SHA256 (JPG)**：`04a97a6cec8083db228f66a824d90e62094156fc3e3eb3d3c710e89a1fe1c905`
- **依据文件与行号**：`content/catalog/lock-families/euro-cylinder-mortise.json` 第 14-16 行（"The most standardised lock family on earth. A 17 mm × 33 mm profile cylinder sits in a mortise case built to DIN 18251..."）。
- **视觉核对**：实际核对画面内容，为清晰标准的欧标槽型锁芯（Euro Profile Cylinder and Thumbturn）机械结构拆解/零件对应工程矢量图，零件分离相互对应，具高清晰工程图质感，无广告与商标。
- **授权状态**：待处理 (未核查)
- **替换状态**：待授权素材替换

### 3. 图片 IMG-ENTRY-03 (行业入口卡)
- **图片编号**：IMG-ENTRY-03
- **本地文件名**：`entry-industry.webp` (带 `entry-industry.jpg` 回退)
- **使用位置**：首页三个任务入口之“行业 · 我要研究全球锁具市场”入口卡上方
- **搜索工具名称**：Brave Image Search (via image_search tool)
- **搜索查询词**：`different types of door locks mortise rim deadbolt euro profile locks comparison`
- **工具返回的原始页面 URL**：`https://sdhhardware.com/2026/08/13/european-mortise-locks-what-are-the-different-types`
- **工具返回的图片直链**：`https://sdhhardware.com/wp-content/uploads/2026/08/European-Mortise-Locks-2.png`
- **作者**：SDH Hardware
- **保存路径**：`assets/images/temp-unlicensed/entry-industry.webp` (及 `.jpg`)
- **像素尺寸**：800 × 533 px
- **文件体积**：WebP 21,198 字节 (~21 KB) / JPG 81,835 字节
- **SHA256 (WebP)**：`b78f8e2df1e4b348934586eb5062ddff1b2afb0070037266f899d0cea13c1c84`
- **SHA256 (JPG)**：`c436c79755353ab92f188005b23c94159d0a0ca7fb7fec9ee1b80f5f81b32a1c`
- **视觉核对**：实际核对画面内容，为多款不同类型机械锁体（插芯锁体、窄体铝门锁体、滚轮锁体、天地钩多点锁体等）并列集合图，直观体现结构与形态差异，绝非单一锁体，无抽象网络图。
- **授权状态**：待处理 (未核查)
- **替换状态**：待授权素材替换

---

## 二、图片一致性表 (强制核对)

| 图片编号 | 图片文件名 | 图片实际内容 | 对应首页入口 | 首页卡片标题 | 图片表达的用户任务 | 目标落地页 (真实路径) | 落地页对应章节 (源文件真实标题) | 一致性判断 | 素材来源 | 授权状态 |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: | :--- | :---: |
| **IMG-ENTRY-01** | `entry-field.webp` | 用户手持智能手机近距离拍摄机械门锁把手与锁体 | 现场入口 | 现场 · 我眼前的这把锁 | 用户拿手机拍摄门锁尝试识别和记录门锁状态 | `/zh/identify.html` | `## 如果你更愿意手动判断`<br>`## 向导做不到什么` | **部分一致**<br>(落地页实际提供五问特征向导与测量规范；拍照识别为规划中·未实现，故判定为部分一致并如实标注) | 外部网络检索临时下载 | 待处理 (未核查) |
| **IMG-ENTRY-02** | `entry-product.webp` | 欧标槽型锁芯与旋钮机械结构工程拆解图 | 产品入口 | 产品 · 我要研发一款智能锁 | 硬件/机械工程师研析锁具机械传动、锁芯尺寸与安装公差 | `/zh/design-guide.html` | `<h2 ...>1. 先认锁：3 大主流门锁类别 + 1 行专项排除</h2>`<br>`<h2 ...>2. 量 5 个数：现场改造关键物理尺寸基准</h2>` | **一致** | 外部网络检索临时下载 | 待处理 (未核查) |
| **IMG-ENTRY-03** | `entry-industry.webp` | 集合展示多种形态各异的机械锁体与五金构型 | 行业入口 | 行业 · 我要研究全球锁具市场 | 技术决策者横向比对全球不同五金标准、锁具种类与机械格局 | `/zh/locks/index.html` | `<div class="locks-portal-header">`<br>`<p>全球机械门锁锁族参数速查矩阵：结构、必测物理公差与标准。</p>` | **一致** | 外部网络检索临时下载 | 待处理 (未核查) |

---

## 三、被放弃的候选图片清单及原因

1. **现场入口候选 1** (`image-search/person-photographing-door-lock-with-smar-1.jpg`)：
   - 放弃原因：Lockly Vision 商业智能锁营销渲染宣传图，手机屏幕显示 App 门铃通话 UI，属于智能家居广告图，非普通机械门锁拍摄。
2. **现场入口候选 2** (`image-search/person-photographing-door-lock-with-smar-2.jpg`)：
   - 放弃原因：白底纯电商智能锁产品图，无拍摄操作者，不符合用户手持手机拍摄的场景要求。
3. **现场入口候选 3** (`image-search/hand-holding-phone-taking-photo-of-door--1.gif`)：
   - 放弃原因：动图文件体积高达 6.4 MB，严重超标，且画面为指纹智能锁安装演示。
4. **产品入口候选 1** (`image-search/euro-profile-cylinder-mortise-lock-explo-2.jpg`)：
   - 放弃原因：图片尺寸仅 78 × 120 px，属于严重模糊的微型缩略图，无法看清机械结构。
5. **产品入口候选 2** (`image-search/mortise-lock-exploded-view-diagram-techn-1.png` 等专利图)：
   - 放弃原因：Google Patents 缩略图抓取长宽比仅 63 × 120 px，分辨率严重受损不达标。
6. **行业入口候选 1** (`image-search/collection-of-different-door-lock-types--4.png`)：
   - 放弃原因：仅展示同一种欧标锁芯的多个角度，属于单一锁体，未展现跨区域跨形态门锁集合。
7. **行业入口候选 2** (`image-search/different-types-of-door-locks-mortise-ri-1.jpg`)：
   - 放弃原因：分辨率仅 500 × 500 px，仅有 Mortise 与 Rim 两款锁芯对比，品类过于单一。

---

## 四、S11-R1b-IMG 高清图片升级记录 (v2 雏形素材)

针对内部工程师评审需求，对首页三张入口卡图片进行了高清横向实拍素材升级（旧图保留在原路径，新图采用 `-v2` 后缀）：

### 1. 图片 IMG-ENTRY-FIELD-V2 (现场入口卡升级：用户人工指定对标图)
- **本地文件名**：`entry-field-v2.webp` (带 `entry-field-v2.jpg` 回退)
- **使用位置**：首页三个任务入口之“现场 · 我眼前的这把锁”入口卡上方 (默认展示)
- **来源链条与生成说明**：
  1. 仓库 `assets/incoming-images/` 目录在当前沙箱中不存在，原始来源文件为用户上传的参考截图 `/tmp/arena-coding-uploads/image-7.png`（PNG 格式，尺寸 1446 × 1118 px）；
  2. 截图内容为 A-Line Distributors 网站上的“Send us your problem: Click.Pick.Send. / Ask Our Experts”业务服务展示界面（网页记载原图文件名为 `ADJ---IMG_2126_adj.jpg`）；
  3. 由于外部网络访问限制，A-Line 原素材文件 `ADJ---IMG_2126_adj.jpg` 未能直接独立下载获取；
  4. 当前文件系直接从截图 `image-7.png` 中精准裁切所得（裁切参数：`-crop 1380x778+35+264`，从 x=35, y=264 起始裁切出宽 1380px、高 778px 的纯净画面），已完全切除截图顶部残留的网页 UI 栏（“全面审查... 现场 FIELD”）与底部白底说明文字；
  5. 裁切后的 1380 × 778 px 纯净图像转存为高清基底 `entry-field-v2.jpg`，并等比缩放生成宽度 800px（800 × 451 px）的 `entry-field-v2.webp`；
  6. **特别声明**：此图为用户上传截图的像素级无损裁切件，并非从 A-Line 官网取得的原始 `ADJ---IMG_2126_adj.jpg` 裸文件。
- **原始参考页面 URL**：`https://www.alinedistributors.com/contact`
- **原文件声明名**：`ADJ---IMG_2126_adj.jpg` (未直接取得原文件，仅取得截图裁切件)
- **作者**：A-Line Distributors / 网站摄影者 (未详)
- **保存路径**：`assets/images/temp-unlicensed/entry-field-v2.webp` (及 `.jpg`)
- **像素尺寸**：JPG 1380 × 778 px / WebP 800 × 451 px
- **文件体积**：WebP 61,670 字节 (~60 KB) / JPG 228,964 字节 (~224 KB)
- **SHA256 (WebP)**：`597ee83e3949a1773820de577d83d5f7a2708d6a74ba9b95f3f1650b6a25ba99`
- **SHA256 (JPG)**：`e8218406255803fb7b85b39bb39388aa4b72a4a15d5f57312307e848e9c606f3`
- **画面客观展示**：操作者双手横持一部装有保护套的智能手机，对准门扇边缘机械锁锁舌（Deadbolt/Latch）与把手进行近距离拍照对焦测量；手机屏幕清晰回显拍摄画面，双手、手机与锁体侧部在画面中心，无水印。
- **打分（满分 100）**：业务语义匹配 38/40，画面清晰与构图 18/20，用户关联性 19/20，协调性 9/10，可追溯性 8/10，**总分 92**（默认候选）。打分依据：元数据及实际目视裁切画面，完全契合“我的门锁能不能安装智能锁”的手机拍照检视语义。
- **授权状态**：待处理 (未核查)
- **授权风险与边界**：**仅内部评审占位，不得公开发布**。

### 2. 图片 IMG-ENTRY-PRODUCT-V2 (产品入口卡升级)
- **本地文件名**：`entry-product-v2.webp` (带 `entry-product-v2.jpg` 回退)
- **使用位置**：首页三个任务入口之“产品 · 我要研发一款智能锁”入口卡上方
- **检索工具**：Brave Image Search (via image_search tool)
- **原始页面 URL**：`https://reddit.com/r/ElectronicsRepair/comments/1lkjhu0/connector_pulled_off_circuit_board_of_smart_lock`
- **图片直链**：`https://preview.redd.it/connector-pulled-off-circuit-board-of-smart-lock-can-it-be-v0-vv2btebzt59f1.jpeg`
- **作者**：缺失 (Reddit 用户上传)
- **保存路径**：`assets/images/temp-unlicensed/entry-product-v2.webp` (及 `.jpg`)
- **原始分辨率**：3024 × 4032 px (裁切中间横向机电结构并缩放为 800 × 533 px)
- **文件体积**：WebP 43,242 字节 (~42 KB) / JPG 59,567 字节
- **SHA256 (WebP)**：`d8889335e6563246cf48d6ecb0bb5ee037569ff30f45f1e60cf18f7ac5902f20`
- **SHA256 (JPG)**：`1af975ba8c6538f4928ab4d497a89f1d9e4e12e79c2513fb4b752b9e04050a7f`
- **获取路径**：image search 检索（`electronic smart door lock disassembled parts exploded`），经下载与裁剪缩放。
- **画面客观展示**：桌面平铺真实智能锁机电核心组件：控制电路板（PCB）、集成微型直流减速电机、精密传动齿轮系、接插件与机械锁壳；真正反映机电一体化工程研发本质，无任何电商广告与品牌大 Logo。
- **授权状态**：待处理 (未核查)
- **授权风险与边界**：**仅内部评审占位，不得公开发布**。

### 3. 图片 IMG-ENTRY-MARKET-V2 (行业入口卡升级)
- **本地文件名**：`entry-market-v2.webp` (带 `entry-market-v2.jpg` 回退)
- **使用位置**：首页三个任务入口之“行业 · 我要研究全球锁具市场”入口卡上方
- **检索工具**：Brave Image Search (via image_search tool)
- **原始页面 URL**：`https://primadecorativehardware.com/pages/trade-show`
- **图片直链**：`https://www.primadecorativehardware.com/cdn/shop/files/2_92e4697d-9bf5-4343-a72f-101399ab219f.jpg`
- **作者**：Prima Decorative Hardware
- **保存路径**：`assets/images/temp-unlicensed/entry-market-v2.webp` (及 `.jpg`)
- **原始分辨率**：1707 × 960 px (展示版生成为 800 × 450 px)
- **文件体积**：WebP 72,832 字节 (~71 KB) / JPG 81,737 字节
- **SHA256 (WebP)**：`8e65a2ac55f7b7a40933985930c98f8c3c7a27ad668486dcaee7656e9e8f8d82`
- **SHA256 (JPG)**：`a1f8fd3d4c6573d780d870635fe38f2f7ad3768ead5313edc60a13956637d941`
- **获取路径**：image search 检索（`door handles and locks display board exhibition hardware`），经下载与缩放。
- **画面客观展示**：国际五金贸易展厅实景，展板与展台上系统性陈列多款机械门锁、锁体、不同面板与把手组合，背景展现行业博览会专业交流空间；高度契合全球锁具行业市场、调研与全景格局，无单一商品特写，无人物正面特写。
- **授权状态**：待处理 (未核查)
- **授权风险与边界**：**仅内部评审占位，不得公开发布**。

---

## 五、首页三大入口候选图片池全量清单 (Home Entry Candidates)

> 存放路径：`assets/images/temp-unlicensed/candidates/`
> 总览拼图路径：`/tmp/home_candidates_sheet.png`
> 说明：所有候选图片均遵循硬性规范（宽>=1200px、无大水印、无人脸特写、无未成年人、非AI图）。授权状态统一标注为“待处理 (未核查)”，授权风险统一标注为“仅内部评审占位,不得公开发布”。

### 1. 现场入口卡候选池 (Field Candidates)
- 对应用户问题：“我的门锁能不能安装智能锁？”
- 语义表达要求：真实用户或安装人员拍摄机械门锁，体现手机拍摄、锁体侧面、锁舌或尺寸核验。

| 候选编号 | 文件名 | 来源页面 URL | 图片直链 / 来源 | 像素尺寸 | SHA256 (WebP / JPG) | 评分明细 (40/20/20/10/10) | 总分 | 是否默认 | 打分依据与画面说明 |
|---|---|---|---|---|---|---|---|---|---|
| **F-1** | `field-cand-1` | `https://www.alinedistributors.com/contact` | 用户上传截图裁切 (`image-7.png`) | 1380×778 (800×451) | `597ee83e39...` / `e821840625...` | 38 + 18 + 19 + 9 + 8 | **92** | **是 (默认)** | 双手持手机近距离横拍机械门锁锁舌，屏幕实时显示取景，完全符合现场拍照识别语义 |
| **F-2** | `field-cand-2` | `https://www.theverge.com/` | `image-search/taking-photo-of-door-lock-with-phone-1.jpg` | 2040×1360 (800×533) | `4d1f22a616...` / `de42496433...` | 28 + 18 + 16 + 8 + 9 | **79** | 否 | 单手持手机在真实门边核对门锁，但偏智能家居 App 界面，扣减部分语义分 |
| **F-3** | `field-cand-3` | `https://smartlockmfg.com/` | `image-search/locksmith-smartphone-door-lock-measure-4.png` | 1659×948 (800×457) | `af32381a86...` / `05c58cb72d...` | 35 + 18 + 18 + 8 + 8 | **87** | 否 | 安装师傅手持卷尺对准木门锁舌面板测量孔距与厚度，工具完备，体现量规尺寸现场排查 |
| **F-4** | `field-cand-4` | `https://smartlockmfg.com/` | `image-search/locksmith-smartphone-door-lock-measure-2.png` | 1706×922 (800×432) | `4e1fe8c2ac...` / `63b9da43e0...` | 34 + 17 + 17 + 8 + 8 | **84** | 否 | 门锁安装孔距与门厚测量示意，带真实直尺与卡尺对准锁孔与门边 |
| **F-5** | `field-cand-5` | `https://lockly.com/` | `image-search/locksmith-smartphone-door-lock-measure-1.jpg` | 2248×1400 (800×498) | `33b393545a...` / `a6f726c7c5...` | 30 + 17 + 16 + 8 + 8 | **79** | 否 | 门体打孔定位与锁芯孔距工程测绘示意图 |
| **F-6** | `field-cand-6` | `https://countrysidelocks.com/` | `image-search/locksmith-taking-photo-of-door-lock-with-2.jpg` | 1440×900 (800×500) | `fd426c1bc0...` / `156b8e84ae...` | 32 + 16 + 17 + 8 + 7 | **80** | 否 | 现场手持工具排查移门/机械锁舌卡阻故障与量测 |

### 2. 产品入口卡候选池 (Product Candidates)
- 对应用户问题：“我要设计、开发或改进一款智能锁。”
- 语义表达要求：智能锁内部机电结构、PCB、电机、离合器、传感器或工程爆炸图。

| 候选编号 | 文件名 | 来源页面 URL | 图片直链 / 来源 | 像素尺寸 | SHA256 (WebP / JPG) | 评分明细 (40/20/20/10/10) | 总分 | 是否默认 | 打分依据与画面说明 |
|---|---|---|---|---|---|---|---|---|---|
| **P-1** | `product-cand-1` | `https://reddit.com/r/ElectronicsRepair/` | `https://preview.redd.it/connector-pulled-off-circuit-board-of-smart-lock...` | 1800×1200 (800×533) | `d8889335e6...` / `1af975ba8c...` | 38 + 18 + 19 + 8 + 9 | **92** | **是 (默认)** | 桌面平铺真实智能锁电路板（PCB）、直流电机、精密减速齿轮与外壳组件，体现机电一体化工程拆解 |
| **P-2** | `product-cand-2` | `https://patents.google.com/patent/US20090113957A1/en` | `image-search/euro-profile-cylinder-lock-exploded-view-1.png` | 2000×1414 (800×565) | `26eb063d89...` / `658ec35a83...` | 36 + 17 + 18 + 8 + 9 | **88** | 否 | 锁芯内部机械离合与弹子结构专利工程爆炸图，纯矢量线条，清晰标注内部各零件位置 |
| **P-3** | `product-cand-3` | `https://patents.google.com/patent/US8292336B2/en` | `image-search/euro-profile-cylinder-lock-exploded-view-3.png` | 2000×1414 (800×565) | `f0475373a6...` / `e4aaeb3f33...` | 35 + 17 + 18 + 8 + 9 | **87** | 否 | 电子机械门锁传动构件与连杆离合结构分解工程图 |
| **P-4** | `product-cand-4` | `https://smartlockmfg.com/` | `image-search/smart-lock-retrofit-thumbturn-adapter-gr-1.jpg` | 1700×1133 (800×533) | `7ad98762ae...` / `7fcb6ecf26...` | 32 + 16 + 16 + 8 + 8 | **80** | 否 | 后装旋钮转接构件与扭矩传动适配轴套实物解剖 |
| **P-5** | `product-cand-5` | `https://tgpsystems.com/` | `image-search/euro-profile-cylinder-mortise-lock-explo-1.jpg` | 1600×1066 (800×533) | `06c3a19b88...` / `2eeb257be7...` | 33 + 17 + 17 + 8 + 8 | **83** | 否 | 机械插芯锁体（Mortise Lock）内部拨轮、弹簧与连杆机械爆炸图 |

### 3. 行业入口卡候选池 (Industry Candidates)
- 对应用户问题：“我要研究全球锁具市场及行业格局。”
- 语义表达要求：多品类机械锁、电子锁、门禁产品的集合，或真实锁具制造、供应链、产业市场场景。

| 候选编号 | 文件名 | 来源页面 URL | 图片直链 / 来源 | 像素尺寸 | SHA256 (WebP / JPG) | 评分明细 (40/20/20/10/10) | 总分 | 是否默认 | 打分依据与画面说明 |
|---|---|---|---|---|---|---|---|---|---|
| **I-1** | `industry-cand-1` | `https://primadecorativehardware.com/` | `https://www.primadecorativehardware.com/cdn/shop/files/2_...jpg` | 1707×960 (800×450) | `8e65a2ac55...` / `a1f8fd3d4c...` | 38 + 18 + 18 + 9 + 9 | **92** | **是 (默认)** | 国际五金贸易博览会多款门锁与拉手专业展板全景陈列，体现多品类产品与市场格局 |
| **I-2** | `industry-cand-2` | `https://www.pdqlocks.com/` | `image-search/door-lock-manufacturing-factory-producti-3.png` | 2000×1334 (800×533) | `bfa9caee74...` / `b8f7223f66...` | 36 + 18 + 18 + 8 + 9 | **89** | 否 | 真实门锁制造工厂自动化装配流水线，体现五金制造工业与供应链场景 |
| **I-3** | `industry-cand-3` | `https://primadecorativehardware.com/` | `image-search/door-handles-and-locks-display-board-exh-5.jpg` | 2000×1500 (800×600) | `cff0e98030...` / `7e8bce9545...` | 35 + 17 + 17 + 8 + 9 | **86** | 否 | 商业展厅全系列机械门锁面板与执手模块化陈列 |
| **I-4** | `industry-cand-4` | `https://depositphotos.com/` | `image-search/collection-of-different-mechanical-door--2.jpg` | 1700×1133 (800×533) | `9c9b583f7f...` / `a6e60b21fa...` | 34 + 17 + 17 + 8 + 8 | **84** | 否 | 包含球形锁、插芯锁、挂锁等多形态锁具集合矩阵 |
| **I-5** | `industry-cand-5` | `https://istockphoto.com/` | `image-search/mechanical-door-locks-collection-white-b-1.jpg` | 1600×1066 (800×533) | `4bb14b0b14...` / `e7e311a2f6...` | 33 + 17 + 16 + 8 + 8 | **82** | 否 | 多规格欧标、美标插芯锁体金属白底多品类并列排布 |
| **I-6** | `industry-cand-6` | `https://archiexpo.com/` | `image-search/locks-display-showroom-exhibition-retail-3.jpg` | 1200×904 (800×602) | `dbdb88c3e6...` / `bf4e4bdf00...` | 32 + 16 + 16 + 8 + 8 | **80** | 否 | 建筑五金展厅工程门锁实物样品展示墙 |

---

## 中文首页三张任务入口卡更新记录 (R13 Entrance Cards Replacement)

本节记录针对首页三大任务入口卡进行的视觉升级与响应式容器优化。被替换的旧素材文件（`entry-field-v2.jpg`、`entry-field-v2.webp`、`entry-product-schematic.svg`、`entry-industry-schematic.svg`）仍保留在仓库内作为历史依据，不再被首页引用。

| 文件名 / 格式 | 对应入口卡位置 | 原图来源 / 上传名 | 像素尺寸 (输出 / 原图) | SHA256 (WebP / JPEG) | 授权状态 / 许可证 | 处理参数与工程说明 |
|---|---|---|---|---|---|---|
| `entry-field-v3.webp`<br>`entry-field-v3.jpg` | 现场 · 我眼前的这把锁 | `candidate-field-mockup.png` (用户选定“选项 2”) | 输出: 800×480 (5:3)<br>原图: 1360×768 (16:9) | WebP: `bab757744367ada3c88b9729711f9b9cd0d05b1f40005aabf6fadbefae4ea111`<br>JPEG: `4d0bfad8d96e225b8bfe5f3d86c88682322466429468178d365b9a405acfe7fb` | **AI 生成示意图，授权待确认**<br>生成方式: 由 Arena 生成;具体生成工具、完整提示词及是否使用参考图未能核实，输入图来源未能核实 | 裁切框: 原图 X:40, Y:0, 1280×768 (左右各切 40px，完整保留双手、手机外壳与屏幕)，等比缩放至 800×480，质量 82 (WebP: 25KB, JPEG: 49KB)。<br>作者/元数据: 无。 |
| `entry-product-v2.webp`<br>`entry-product-v2.jpg` | 产品 · 我要设计或开发一款锁 | `image-8.png` (CANDI-01) | 输出: 1200×609 (1.97:1)<br>原图: 1920×975 (1.97:1) | WebP: `6a6fa0968697c10e21de78c37d3932c5862db138c2a00037b1097868055d6011`<br>JPEG: `ab72500aa66f58aa705ba4def17cba2f344e1a3c5cdc9528fd74f46d883c1329` | **用户提供，授权待确认**<br>来源: 来源未知，作者未知 | 不裁切，完整保留主锁体与所有两端联动杆件与锁钩；等比缩放至 1200×609，质量 82 (WebP: 21KB, JPEG: 48KB)。容器采用 `#405266` 配合 `object-fit: contain`。<br>作者/元数据: 无。 |
| `entry-industry-v2.webp`<br>`entry-industry-v2.jpg` | 行业 · 全行业探索者 | `image-9.png` (CANDI-02) | 输出: 800×480 (5:3)<br>原图: 1311×1115 (1.18:1) | WebP: `05b2670a514991dd3ee89ee17e88a47f5b26a0cb12e7177041b4badee7d89e28`<br>JPEG: `6e2f0c79a676ca6acd85a2c7df7d6ae058ee08ddb1a9ad738dec6d1ab3b259eb` | **用户提供，授权待确认**<br>来源: 来源未知，作者未知 | 裁切框: 原图 X:0, Y:180, 1311×786 (裁去顶部部分钥匙架与底部空桌面，保留立式 DIN 锁体及全排欧标/美标锁芯)，等比缩放至 800×480，质量 82 (WebP: 68KB, JPEG: 89KB)。<br>作者/元数据: 无。 |

### 占位与后续替换说明 (Placeholders and Replacement Roadmap)
1. **现阶段定位**：本轮三张入口卡图片均作为方案确定后的正式原型占位，不代表正式商业授权已经完备；
2. **替换计划**：现场入口后续计划以项目组团队自拍的真实木门/欧标锁实装照片替代；产品与行业图待取得正式工程图纸/摄影权授权后再行替代；
3. **安全确认**：本文件 `docs/image-sources.md` 处于 `docs/` 目录，构建脚本明确排除该目录进入发布产物 `_site`。

---

## 中文首页三张任务入口卡更新记录 (R14 Entrance Cards Optimization & Tight Crop)

本节记录 r14 轮次对中文首页三张入口卡进行的尺寸统一升级（1200×720，5:3）、产品卡切换为白底智能锁机电爆炸图（`image-13.png` Z 紧裁方案），以及响应式 CSS 容器容器优化。本轮生成的新图取代 r13 的同名用途记录。

| 文件名 / 格式 | 对应入口卡位置 | 原图来源 / 上传名 | 像素尺寸 (输出 / 原图) | SHA256 (WebP / JPEG) | 授权状态 / 许可证 | 处理参数与工程说明 |
|---|---|---|---|---|---|---|
| `entry-field-v3.webp`<br>`entry-field-v3.jpg` | 现场 · 我眼前的这把锁 | `candidate-field-mockup.png` (用户选定“选项 2”) | 输出: 1200×720 (5:3)<br>原图: 1360×768 (16:9) | WebP: `9c1c4cda0508caf8bbc70e6d5e095d575b7823822740aecc288f354c2c4d7538`<br>JPEG: `b4e88c3c5ae601207f96bcd3e4531b7f2aa8ac5d5a22c6096ab6277a75030174` | **AI 生成示意图，授权待确认**<br>生成方式: 由 Arena 生成;具体生成工具、完整提示词及是否使用参考图未能核实，输入图来源未能核实 | 裁切框: 原图 X:40, Y:0, 1280×768 (左右各切 40px，完整保留双手、手机外壳与屏幕)，等比缩放至 1200×720，质量 82 (WebP: 45KB, JPEG: 91KB)。<br>作者/元数据: 无。取代 r13 800×480 导出件。 |
| `entry-product-v3.webp`<br>`entry-product-v3.jpg` | 产品 · 我要设计或开发一款锁 | `image-13.png` (用户提供) | 输出: 1200×720 (5:3)<br>原图: 1890×1063 (16:9) | WebP: `3742b4a94f671191af779ca685286b9f0d6ae89059ed7f812adbb09f3351b15f`<br>JPEG: `31362c3460726f17c07d70606e983d370cd4a1420020f297901ef6c44dd5309e` | **用户提供，授权待确认**<br>来源: 来源未知，作者未知 | Z 方案紧裁: 像素分析得出零件包围盒 X:472–1648, Y:76–1015 (1177×940)。计算最小 5:3 窗口 X:225, Y:46, 1665×999 (四周余量: 左 14.8%, 右 14.5%, 上 3.0%, 下 3.0%，主体占宽 70.7%)。完整保留全部零件无裁切，等比缩放至 1200×720，质量 82 (WebP: 32KB, JPEG: 62KB)。容器背景设为 #f5f5f5。目视确认无水印、无品牌标志、无除小键盘按键外的文字。取代 r13 的 entry-product-v2 (image-8 r14 起不再用于首页)。 |
| `entry-industry-v2.webp`<br>`entry-industry-v2.jpg` | 行业 · 全行业探索者 | `image-9.png` (用户提供) | 输出: 1200×720 (5:3)<br>原图: 1311×1115 (1.18:1) | WebP: `ee11409de666712f02c2fd6662e3a0e2119ece7257d4557d84c969a56eb0db20`<br>JPEG: `72acf5984e8f8c6c19012e814acc036dab1ca262ce4577b7ab156afaf6df1743` | **用户提供，授权待确认**<br>来源: 来源未知，作者未知 | 裁切框: 原图 X:0, Y:180, 1311×786 (裁去顶部部分钥匙架与底部空桌面，保留立式 DIN 锁体及全排欧标/美标锁芯)，等比缩放至 1200×720，质量 82 (WebP: 122KB, JPEG: 170KB)。<br>作者/元数据: 无。取代 r13 800×480 导出件。 |

### 旧文件与引用检查说明
- **旧现场图 (`entry-field-v2.jpg` / `entry-field-v2.webp`)**：检查全仓库除版权记录说明外无任何页面、CSS、脚本引用。因版权合规与第三方零售商水印问题，已于 r14 执行清除操作，其历史版本永久保留于 Git 提交历史中。
