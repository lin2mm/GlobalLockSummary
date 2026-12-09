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
- **使用位置**：首页三个任务入口之“现场 · 我眼前的这把锁”入口卡上方
- **检索与提供方式**：用户直接提供真实样例参考截图（`image-7.png`，来自 A-Line Distributors "Send us your problem / Click.Pick.Send." 专题服务），无损高精度提取核心对焦画面
- **原始页面 URL**：`https://www.alinedistributors.com/` (Send us your problem: Click.Pick.Send.)
- **原始素材文件名**：`ADJ---IMG_2126_adj.jpg`
- **作者**：A-Line Distributors
- **保存路径**：`assets/images/temp-unlicensed/entry-field-v2.webp` (及 `.jpg`)
- **高精提取分辨率**：1380 × 870 px (生成为 800 × 504 px 紧凑 WebP/JPG)
- **文件体积**：WebP 23,944 字节 (~23 KB) / JPG 102,722 字节
- **SHA256 (WebP)**：`60d1f0b03e5c761294773e6ff5abb2792e4b8bf922a9d50bf4536afd1eb9fb30`
- **SHA256 (JPG)**：`a9bc41d3a3185233ce6e8efb8ffb7f4ff4a5473a6ab7f79239b12be97021c995`
- **获取路径**：用户提供截图直接提取门锁拍摄主体画面并转码，精准表达“双手持智能手机横屏拍摄门锁锁舌侧面与旋钮/锁芯以核对兼容性与量测尺寸”的真实场景。
- **画面客观展示**：操作者双手横持一部装有防护壳的智能手机，后置摄像头正对门扇侧边的机械插芯锁舌（Latch/Deadbolt）与把手进行近距离拍照取景；手机屏幕实时显示门锁侧边取景画面，门锁、把手、双手与手机屏幕构图完整且处于画面视觉正中心，无电商水印。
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

### 现场快速检索候选图片池 (Field Entry Candidates)

> 存放路径：`assets/images/temp-unlicensed/candidates/`
> 用途：现场快速检索入口卡候选图池（用于技术评审与用户多选）。当前入口卡默认绑定候选 1 (`field-cand-1`)。

| 候选编号 | 原始文件名 / 标题 | 本地存储文件 | 来源网站 / 直链 | 原始分辨率 | 授权状态 | 授权风险等级 |
|---|---|---|---|---|---|---|
| **候选 1** (默认选定) | ADJ---IMG_2126_adj.jpg / "Ask Our Experts" 手持手机测量门锁实物照 | `field-cand-1.jpg`<br>`field-cand-1.webp` | A-Line Distributors (`https://www.alinedistributors.com/contact`) | 1380×870 | 待处理 (未核查) | 仅内部评审占位,不得公开发布 |
| **候选 2** | The Verge 门锁检测实拍 | `field-cand-2.jpg`<br>`field-cand-2.webp` | The Verge (`https://www.theverge.com/`) | 2040×1360 | 待处理 (未核查) | 仅内部评审占位,不得公开发布 |
| **候选 3** | SmartLockMfg 现场门体与锁体规整实测图 | `field-cand-3.jpg`<br>`field-cand-3.webp` | SmartLockMfg (`https://smartlockmfg.com/how-to-measure-a-door-for-smart-lock`) | 1659×948 | 待处理 (未核查) | 仅内部评审占位,不得公开发布 |
| **候选 4** | SmartLockMfg 门锁安装孔距与厚度工程测绘图 | `field-cand-4.jpg`<br>`field-cand-4.webp` | SmartLockMfg (`https://smartlockmfg.com/how-to-measure-a-door-for-smart-lock`) | 1706×922 | 待处理 (未核查) | 仅内部评审占位,不得公开发布 |
| **候选 5** | Lockly 门体锁体深度实测对照图 | `field-cand-5.jpg`<br>`field-cand-5.webp` | Lockly (`https://lockly.com/`) | 2248×1400 | 待处理 (未核查) | 仅内部评审占位,不得公开发布 |
| **候选 6** | GuidingTech 门锁检视与拍照对照图 | `field-cand-6.jpg`<br>`field-cand-6.webp` | GuidingTech (`https://www.guidingtech.com/`) | 900×618 | 待处理 (未核查) | 仅内部评审占位,不得公开发布 |
