# 反馈视图与数据契约设计 (Feedback View & Data Contract)

## 1. 概述与核心定位
GlobalLockSummary 作为面向全球锁匠、硬件工程师与门锁改装爱好者的技术知识库，其反馈系统必须兼顾**低摩擦输入**（无需注册、无多余验证）与**高信噪比结构化采集**。

本站坚持**无依赖前端轻量化交互**，并在无后端私有服务器的情况下，依托 Cloudflare Workers/Pages Functions 与 D1 关系型数据库完成反馈数据的无感接收与持久化存储。

---

## 2. D1 数据库字段与数据契约 (Data Contract)

反馈提交的数据契约直接映射到 Cloudflare D1 实例中的 `feedbacks` 表：

| 字段名称 (Column) | 类型 (Type) | 必填 (Nullable) | 约束 / 示例值 | 业务定义与用途 |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `INTEGER` | NOT NULL | PRIMARY KEY AUTOINCREMENT | 自增主键 |
| `page_url` | `TEXT` | NOT NULL | `/zh/design-guide.html` | 提交反馈时所在的来源页面路径与哈希 |
| `feedback_type` | `TEXT` | NOT NULL | `correction` / `suggestion` / `inquiry` | 反馈分类（参数更正、功能建议、技术咨询） |
| `field_name` | `TEXT` | NULL | `torqueNm` / `dimensionsMm` | 指向具体技术参数名或章节锚点（可选） |
| `content` | `TEXT` | NOT NULL | 最长 2,000 字符 | 用户反馈核心描述与依据 |
| `contact` | `TEXT` | NULL | 邮箱或社交账号 | 选填的联系方式，用于后续技术核对 |
| `created_at` | `DATETIME` | NOT NULL | `CURRENT_TIMESTAMP` | 记录入库时间（UTC） |
| `status` | `TEXT` | NOT NULL | DEFAULT `'pending'` (`pending` / `verified` / `rejected`) | 审核流转状态 |

---

## 3. Cloudflare Pages Function 处理契约 (`/api/feedback`)

### 3.1 运行时环境变量与降级策略
1. **D1 数据库绑定**：`env.DB`（必需，写入失败则返回结构化错误）。
2. **Turnstile 人机验证**：`env.TURNSTILE_SECRET`。
   - **平滑降级机制**：若部署环境变量未注入 `TURNSTILE_SECRET`，Functions 必须**静默跳过验证**，放行有效请求，防止阻断正常业务。
3. **Webhook 告警**：`env.FEEDBACK_WEBHOOK_URL`（若配置则异步推送通知至通知中心，不阻塞 HTTP 响应）。

### 3.2 接口状态码契约
- `200 OK`：`{ "success": true, "id": 123, "message": "Feedback recorded successfully" }`
- `400 Bad Request`：`{ "success": false, "error": "Missing required content or invalid type" }`
- `403 Forbidden`：`{ "success": false, "error": "Human verification failed" }`（仅在 TURNSTILE_SECRET 存在且 token 无效时触发）
- `500 Internal Error`：`{ "success": false, "error": "Database write failure" }`

---

## 4. 前端交互体验规范 (UI & UX Guidelines)

1. **三维分类明确**：区分“数据勘误”（提供实测/官方凭证）、“补充新锁型”（建议收录）与“工程交流”。
2. **免登录低摩擦**：联系方式明确标注为“选填（仅用于核实技术凭证）”，杜绝强迫收集个人隐私。
3. **提交状态闭环**：
   - 提交前：表单内联轻量校验；
   - 提交中：按钮 Loading 状态，禁用重复点击；
   - 提交后：就地淡入绿色轻提示框（“感谢反馈！数据已入库流转”），并在 3 秒内恢复表单或保留只读凭据。
