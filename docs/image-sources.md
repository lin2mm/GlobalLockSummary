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
