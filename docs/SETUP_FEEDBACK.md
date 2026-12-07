# 反馈系统极简运维指南 (SETUP_FEEDBACK.md)

本站采用 Cloudflare Pages Functions (`/api/feedback`) 提供无需跳转第三方平台的原生反馈处理接口。

---

## 运维工程师需知

1. **环境由 Cloudflare 统一管理**：
   - D1 数据库、环境变量绑定、Turnstile 人机校验均在 Cloudflare 控制台完成。
   - 平台对数据库写操作拥有原生确认弹窗与审计日志。
   - **你只需做两件事**：
     - **第一件事**：在 Cloudflare Pages 后台粘贴 Webhook 变量 `FEEDBACK_WEBHOOK_URL`（飞书/钉钉/企业微信机器人），或在变量中配置 `FEEDBACK_FORM_URL`。
     - **第二件事**：在网站任意页面底部的反馈组件中，点击提交测试一次，确认群消息或表单正常送达。

2. **当前未配置状态 (默认保守响应)**：
   - 当前 Cloudflare 状态：D1 暂未绑定、Turnstile 未配置、Webhook 未配置。
   - 接口逻辑守则：当上述后端均未就绪时，`/api/feedback` 自动返回 `HTTP 503 not_configured`。
   - 前端界面守则：直接提示“**接口暂未启用，请使用复制或表单链接**”，绝对不伪造虚假成功提示。
