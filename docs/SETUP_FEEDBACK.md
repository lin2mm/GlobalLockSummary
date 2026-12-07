# 反馈系统极简运维指南 (SETUP_FEEDBACK.md)

本站采用 Cloudflare Pages Functions (`/api/feedback`) 提供无需跳转第三方平台的原生反馈处理接口。

---

## 运维工程师需知

1. **当前已就绪组件**：
   - **D1 数据库**：`gls-feedback` 已创建并成功绑定为 `DB` 环境变量（生产环境与预览环境均已绑定）。系统原生具备持久化存储能力。
   - **Turnstile 人机校验**：设为**可选组件**（目前未配置）。当服务端未配置 `TURNSTILE_SECRET` 时，系统自动跳过人机验证，绝对不会返回 403 错误阻拦正常反馈。

2. **你只需做的一件事**：
   - **在 Cloudflare Pages 后台粘贴 Webhook 变量**：
     - 进入 Cloudflare 控制台 -> Workers & Pages -> 项目设置 -> Environment Variables。
     - 添加 `FEEDBACK_WEBHOOK_URL` 变量（填入企业微信/飞书/钉钉机器人 Webhook 地址）。
     - *(可选)* 若希望配置外置备用表单链接，可添加 `FEEDBACK_FORM_URL` 变量。
   - **在网站任意页面底部的反馈卡片中，点击提交测试一次**：
     - 确认成功收到带有 `GLS-` 工单号的响应。
     - 若此时 Webhook 未配置，系统依然会安全入库 D1，并提示 `提交成功！工单号：GLS-xxxx (已记录入库，通知未配置)`。
