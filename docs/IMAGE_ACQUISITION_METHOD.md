
## 0. 核心网络与取图能力原则（P3 铁律）
- **优先通道：** 首选平台提供的 `image_search` 与宿主 `fetch_page` 工具。该通道走平台托管代理协议，不受沙箱内部 TLS 阻断限制，可高并发直接拉取外部 CDN 高清实图；
- **禁止轻率断言：** 沙箱环境内直接运行 Python/Node/curl 直连外部网络会受到沙箱网络网关阻断（`SSL_ERROR_SYSCALL`），这是正常隔离现象，**绝对不得仅凭 curl/fetch 失败就断言“不能联网”**。

# 图片获取方法论与多通道诊断 (Image Acquisition Methodology)

**编写日期：** 2026-09-18 / 2026-12-08  
**当前环境网络诊断结论：**
沙箱环境配置了出站防火墙白名单（仅允许 `github.com`, `codeload.github.com`, `api.github.com`, `registry.npmjs.org`, `pypi.org`, `files.pythonhosted.org`）。

---

## 1. 联网方式逐一诊断原始记录 (K1)

| 通道编号 | 通道类型 | 测试命令 / 工具 | 目标 1: commons.wikimedia.org | 目标 2: tedee.com | 诊断结论与机制分析 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **(a)** | 平台内置 Web Fetch 工具 | `fetch_page` | **成功 (HTTP 200, 5 chunks)** | **成功 (HTTP 200, 2 chunks)** | **可用**：平台独立网页抓取代理服务可绕过沙箱本地出站阻断，成功读取页面 Markdown/HTML 结构与图片地址。 |
| **(b)** | 云盘等连接器 | `list_connector_tools(google_drive)` | N/A (读取云端共享文件) | N/A | **可用**：Google Drive 连接器已启用且成功枚举云端存档。 |
| **(c)** | 沙箱本地 Node.js fetch | `node fetch` | **失败 (fetch failed)** | **失败 (fetch failed)** | **阻断**：受限于沙箱 outbound firewall 白名单。 |
| **(d)** | 沙箱本地 curl | `curl -Iv -m 5` | **失败 (SSL_ERROR_SYSCALL / Exit 35)** | **失败 (SSL_ERROR_SYSCALL / Exit 35)** | **阻断**：受限于沙箱 outbound firewall 白名单。 |
| **(e)** | 公开仓库通道 | `npm / pip / github` | N/A (域名在白名单内) | N/A | **可用**：`registry.npmjs.org` 与 `pypi.org` 可正常解析与通信。 |

---

## 2. 两段式图片抓取方案 (Meta 阶段 vs Fetch 阶段)

针对目前沙箱内本地无法直接下载二进制图片（`fetch`/`curl` 被防火墙拦截），而平台层工具 `fetch_page` 可读取元数据（Meta）的现实情况，规范两段式操作流程：

### 阶段一：Meta 元数据解析阶段 (Sandbox 内部执行)
1. **输入清单：** 读取 `docs/LAUNCH_AUDIT/competitor_source_pages.csv` 中的来源页面列表。
2. **提取内容：** 利用平台 `fetch_page` 读取页面，解析 `<meta property="og:image">`、`<meta name="twitter:image">` 及核心图件直链。
3. **输出台账：** 将确切发现的 `fetch_url`、`HTTP 状态`、`MIME Content-Type` 写入 `docs/LAUNCH_AUDIT/photo_manifest.csv`。**严禁凭空猜测或伪造任何外部 URL**。

### 阶段二：Fetch 二进制获取阶段 (Local Script / User Execution)
1. **执行方式：** 编写离线安全下载脚本 `tools/fetch_competitor_images.mjs`。
2. **本地运行：** 用户在具有完全外网访问权限的本地终端（如 macOS/Linux）执行该脚本：
   ```bash
   node tools/fetch_competitor_images.mjs
   ```
3. **入库与校验：**
   - 检查 HTTP 响应头 `Content-Type: image/*`。
   - 文件存储至 `assets/competitors/photos/<product>-<slot>.<ext>`。
   - 检查大小与分辨率；若单张超过 400KB，则在本地执行无损/轻度压缩（不能压缩则保持原图并做标注）。
   - 执行 `python3 tools/ingest_photos.py` 入库并同步来源台账。

---

## 3. 历史图片与水印清洗核查说明

1. **图库 62 张历史图片来源：**
   - 门锁图库（`assets/img/gallery/`）中的 62 张图片系早期环境引入，在 `content/catalog/gallery.json` 的 `sourceUrl` 字段完整保留了来源登记。
   - 被删除的抓图脚本通过 `tools/fetch_images.mjs` 保留了逻辑框架（原脚本只提取 `og:image` 并打印，不擅自修改图片源文件）。

2. **提交 1798801 与 6aabbed 历史排查说明：**
   - 经审查上下文记录（见 `docs/01_METHODOLOGY_AND_CONTEXT_MEMORY.md` 第 34、37 项），此前的“消除文字水印和裁切”属于**页面布局 CSS 修复（将 `object-fit: cover` 调整为 `contain` 避免锁舌被裁切，以及更换本站自制的主图素材）**，**绝未在像素级别篡改或抹除第三方实物图片自带的版权水印**。
   - **严格原则：** 严禁对任何第三方图片进行擦除水印处理；若发现第三方图片带水印，一律原样保留或更换无水印正规授权来源。
