# Cloudflare Pages 工程师反馈系统后台配置指南 (SETUP_FEEDBACK.md)

本指南针对站内工程师反馈接口（`/api/feedback`）与 Cloudflare Pages 运行时环境。
按照以下最简两步完成后台配置即可激活 D1 数据库存储与 Webhook 实时通知，全程零前端敏感信息泄露。

---

## 步骤一：创建并绑定 Cloudflare D1 数据库 (第一步)

1. **创建 D1 数据库**：
   - 登录 Cloudflare Dashboard → 左侧 **Storage & Databases** → **D1 SQL Database**。
   - 点击 **Create Database**，输入名称 `gls-feedback` 并创建。
2. **绑定至 Pages 项目**：
   - 进入 **Workers & Pages** → 选择本项目 `globallocksummary`。
   - 进入 **Settings** → **Functions** → **D1 Database Bindings**。
   - 点击 **Add binding**：
     - **Variable name（变量名）**：必须输入 `DB`
     - **D1 database（数据库选择）**：选择刚刚创建的 `gls-feedback`
   - 保存绑定。
3. **执行数据库表迁移初始化**：
   在本地终端使用 Wrangler 或在 Cloudflare D1 控制台 Console 执行 `migrations/0001_feedback.sql`：
   ```bash
   npx wrangler d1 execute gls-feedback --file=migrations/0001_feedback.sql
   ```
   *说明：表字段严格限定为 `(ticket, created_at, lang, page, category, message, contact, status, notify_status, ua)`，状态默认为 `new`。*

---

## 步骤二：配置服务端环境变量 (第二步)

在 Pages 项目的 **Settings** → **Environment variables** → **Production** 中添加：

1. **`FEEDBACK_WEBHOOK_URL`**（敏感加密存储，Secret）：
   - 填入用于接收告警的 Webhook 地址（支持飞书群机器人、企业微信或钉钉机器人）。
   - 由 Cloudflare Function 服务端在收到反馈后向该地址 POST 消息，浏览器前端绝不接触此地址。
2. **`FEEDBACK_FORM_URL`**（公开变量，可选）：
   - 若需外部第三方表单（如 Tally / Google Forms）作为兜底入口，在此填入公开表单链接。
   - 前端通过 `GET /api/feedback-config` 动态拉取，无需在页面模板或 Git 仓库中写死。
3. **`TURNSTILE_SECRET` 与 `TURNSTILE_SITE_KEY`**（可选，人机验证）：
   - 若启用 Cloudflare Turnstile 防刷，分别填入对应 Secret 和公开 Sitekey。

---

## 统一错误码与接口状态契约说明

- `not_configured` (HTTP 503)：Pages 后台尚未绑定 `env.DB` 且未配置 `env.FEEDBACK_WEBHOOK_URL`。
- `missing_fields` (HTTP 400)：必填内容 `message` 为空或少于 3 个字符。
- `turnstile_failed` (HTTP 403)：启用了 Turnstile 但人机验证未通过。
- `storage_failed` (HTTP 500)：D1 数据库插入执行异常。
- `notify_failed` (HTTP 200, 警示)：D1 存储成功，但 Webhook 发送失败（`notified: false`，不阻断工单落库）。
- 蜜罐字段（`website` / `hp`）：机器人误填时返回 HTTP 200 假成功（`stored: false, notified: false`），不落库不报警。
