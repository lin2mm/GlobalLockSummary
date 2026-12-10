# Cloudflare Pages 重定向与路由规范说明 (REDIRECT_PLAN.md)

## 1. 规则来源与 Cloudflare Pages 限制核对

根据 Cloudflare Pages 官方文档规范（[Cloudflare Pages Redirects Documentation](https://developers.cloudflare.com/pages/configuration/redirects/)）：
- **规则上限**：单个 `_redirects` 文件最多支持 **2,000 条静态度重定向规则**（当前站内共 18 条，远低于限制）。
- **文件位置**：静态构建输出目录的根目录（即 `_site/_redirects`，通过工程 `public/_redirects` 随构建自动复制至产物根目录）。
- **语法格式**：`<source_path> <target_url> [status_code]`，每行一条。默认状态码为 302，需永久跳转时显式指定 301。
- **匹配机制与通配符**：
  - 支持通配符 `*` 与占位符 `:splat`；
  - 路径严格匹配大小写；
  - **优先级**：先匹配静态文件与 Pages Functions 路由。若存在对应的实体静态 HTML 或 Functions 路由，静态请求优先响应；若对应文件不存在或触发重定向配置，`_redirects` 按文件自上而下的声明顺序执行第一条匹配项。
- **与 Pages Functions 路由的关系**：
  - Pages Functions 映射于 `/functions` 目录或 `/api/*`。
  - `_redirects` 严禁劫持 `/api/*` 路径。当前规则中所有重定向源均仅为 `/lock/*`、根别名 `/competitors` 及 `.html` 扩展名，完全不涉及 `/api/*` 命名空间。

## 2. 当前 `public/_redirects` 规则清单与设计目的

| 序号 | 来源路径 (Source Path) | 目标路径 (Target URL) | 状态码 | 设计目的与业务理由 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `/competitors` | `/zh/competitors` | 301 | 顶层短链接别名直达中文竞品对比总览 |
| 2 | `/competitors-timeline` | `/zh/competitors-timeline` | 301 | 顶层短链接别名直达中文时间线总览 |
| 3 | `/zh/lock/nuki-3` | `/zh/competitors-nuki-3` | 301 | 兼容旧版锁具编号路径，重定向至规范竞品子页 |
| 4 | `/en/lock/nuki-3` | `/en/competitors-nuki-3` | 301 | 兼容英文旧版锁具编号路径 |
| 5 | `/zh/lock/nuki-4` | `/zh/competitors-nuki-4-pro` | 301 | 兼容 Nuki 4 旧编号路径 |
| 6 | `/en/lock/nuki-4` | `/en/competitors-nuki-4-pro` | 301 | 兼容英文 Nuki 4 旧编号路径 |
| 7 | `/zh/lock/tedee-go` | `/zh/competitors-tedee-go` | 301 | 兼容 Tedee GO 旧编号路径 |
| 8 | `/en/lock/tedee-go` | `/en/competitors-tedee-go` | 301 | 兼容英文 Tedee GO 旧编号路径 |
| 9 | `/zh/lock/tedee-pro` | `/zh/competitors-tedee-pro` | 301 | 兼容 Tedee PRO 旧编号路径 |
| 10 | `/en/lock/tedee-pro` | `/en/competitors-tedee-pro` | 301 | 兼容英文 Tedee PRO 旧编号路径 |
| 11 | `/zh/lock/danalock-v3` | `/zh/competitors-danalock-v3` | 301 | 兼容 Danalock V3 旧编号路径 |
| 12 | `/en/lock/danalock-v3` | `/en/competitors-danalock-v3` | 301 | 兼容英文 Danalock V3 旧编号路径 |
| 13 | `/zh/lock/yale-linus-l2` | `/zh/competitors-yale-linus-l2` | 301 | 兼容 Yale Linus L2 旧编号路径 |
| 14 | `/en/lock/yale-linus-l2` | `/en/competitors-yale-linus-l2` | 301 | 兼容英文 Yale Linus L2 旧编号路径 |
| 15 | `/zh/competitors.html` | `/zh/competitors` | 301 | 去除 .html 后缀，规范化 Canonical URL |
| 16 | `/en/competitors.html` | `/en/competitors` | 301 | 英文去除 .html 后缀 |
| 17 | `/zh/competitors-timeline.html`| `/zh/competitors-timeline` | 301 | 时间线中文去除 .html 后缀 |
| 18 | `/en/competitors-timeline.html`| `/en/competitors-timeline` | 301 | 时间线英文去除 .html 后缀 |

## 3. 硬停止项合规原则与防越权流程

**硬停止项定义**：
1. 需要密钥、凭据或 Token；
2. 需要删除仓库或线上已有历史数据；
3. 需要新增或变更重定向规则（`_redirects`）、路由映射、域名配置；
4. 需要合并分支或关闭 PR；
5. 发现隐私敏感数据或安全隐患。

**未来处置标准流程**：
- 严禁擅自直接创建或改动 `public/_redirects`、Cloudflare Pages 路由规则或 DNS 配置；
- 若遇到路由与重定向需求，**仅编写方案文档（如 `docs/REDIRECT_PLAN.md`），在报告中详述变更原因、待增规则与预期影响，等待用户显式确认并授权后，方可实施**。
