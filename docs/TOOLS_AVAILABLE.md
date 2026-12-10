# GlobalLockSummary 会话可用工具与能力登记表 (Tools Available)

**登记日期：** 2026-12-08  
**会话分支：** `arena/sync-kp`

---

## 1. 可用工具清单与最小调用测试记录

| 工具名称 | 核心用途与能力范畴 | 最小调用测试命令 / 参数 | 原始返回状态 | 注意事项与调用铁律 |
| :--- | :--- | :--- | :---: | :--- |
| **`image_search`** | 外部网络高清产品图、实物图检索与保存 | `query: "Nuki Smart Lock Ultra product photo", count: 1` | **success** (获取 647KB 官方 WebP) | **首选抓图通道**；严禁使用生成工具伪造竞品实物图 |
| **`fetch_page`** | 远程网页结构解析、正文与 `og:image` 提取 | `url: "https://nuki.io/en/products/smart-lock-ultra"` | **success** (HTTP 200, 3 chunks) | 来源 URL 必须完整，不得省略；用于核实来源出处 |
| **`web_search`** | 互联网最新行业公开事实与规格搜索 | `query: "Nuki Smart Lock Ultra specifications", depth: 1` | 可用 | 弥补沙箱离线缺陷，所有断言须带来源引用 |
| **`bash`** | 容器内 Shell 命令执行与代码构建 | `node build.mjs && npm test` | **success** (Exit code 0) | 沙箱直连外网被网关拦截为正常隔离，禁止断言“不能联网” |
| **`google_drive`** | 云端工程存档与数据文档读取 | `read_file_text(file_id: ...)` | **success** (成功提取 CSV 文本) | 用于读取用户网盘中的沉淀资产与失败日志 |
| **`notion` / `supabase`** | 知识库与后端连接器 | `list_connector_tools` | 已启用 | 遵守防泄露铁律，不向前端暴露数据库凭据 |

---

## 2. 工具调用规范守则
1. **真实性第一：** 严禁使用 AI 图像生成工具（如 `generate_image`）伪造竞品实物图、实测图或拆解图；
2. **多通道核验：** 每次遇到外部数据需求，优先通过 `image_search`、`fetch_page` 与 `web_search` 获取一手资料；
3. **会话首测要求：** 以后每个新会话启动时，必须首先查阅并更新此表。
