# Cloudflare Pages 工程师反馈系统后台配置指南 (SETUP_FEEDBACK.md)

本指南针对站内工程师反馈接口（`/api/feedback`）与 Cloudflare Pages 运行时环境。
Cloudflare D1 数据库创建、环境变量绑定与 Turnstile 人机验证均在 Cloudflare 控制台执行，平台对数据库写操作与绑定变更具备安全确认弹窗。

---

## 运维工程师只需执行的两件事

作为仓库维护者或运营人员，您只需执行以下两项极简操作：

1. **粘贴 Webhook 地址（或配置外部备用表单链接）**：
   - 登录 Cloudflare 控制台，进入 Pages 项目 `globallocksummary` 的 **Settings** -> **Environment variables**。
   - 添加加密变量（Secret）**`FEEDBACK_WEBHOOK_URL`**：填入飞书、企业微信或钉钉群机器人的 Webhook 地址。
   - *(可选)* 添加公开变量 **`FEEDBACK_FORM_URL`**：填入您的在线问卷链接（如 Tally 或 Google Forms）。
2. **网页端提交测试一次**：
   - 打开任意线上页面的底部反馈栏，输入测试文字并点击“直接提交”，验证工单号生成或群机器人推送是否正常到达。

---

## 平台级资源说明（由 Cloudflare 托管）

- **D1 数据库与绑定**：由 Cloudflare 平台提供 SQLite 边缘分布式存储，表结构由 `migrations/0001_feedback.sql` 定义。
- **Turnstile 校验**：由 Cloudflare 边缘人机防护网关接管，前端动态从 `/api/feedback-config` 获取公开 Site Key，服务端使用 Secret 校验。
- **未配置状态保护**：在 D1 未绑定且 Webhook 未配置的环境下，`/api/feedback` 自动返回 `HTTP 503 not_configured`，前端提示“接口暂未启用，请使用复制或表单链接”，严禁虚假成功。
