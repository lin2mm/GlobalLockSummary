# Cloudflare Pages 工程师反馈系统后台配置指南 (SETUP_FEEDBACK.md)

本指南针对站内工程师反馈接口（`/api/feedback`）与 Cloudflare Pages 运行时环境。
按照以下最少步骤完成配置即可激活 D1 数据库存储与 Webhook 实时通知，全程零前端敏感信息泄露。

---

## 步骤一：创建并绑定 Cloudflare D1 数据库 (最优先)

1. **登录控制台**：
   访问 Cloudflare Dashboard → 左侧菜单 **Storage & Databases** → **D1 SQL Database**。
2. **创建数据库**：
   点击 **Create Database**，输入名称 `gls-feedback`，点击 **Create**。
3. **绑定至 Pages 项目**：
   - 进入 **Workers & Pages** → 点击本项目（`globallocksummary`）。
   - 进入 **Settings** → **Functions** → 滚动到 **D1 Database Bindings**。
   - 点击 **Add binding**：
     - **Variable name（变量名）**：必须输入 `DB`
     - **D1 database（数据库选择）**：选择刚刚创建的 `gls-feedback`
   - 点击 **Save**。
4. **初始化数据表结构（单条命令）**：
   在本地终端或使用 Cloudflare Wrangler CLI 执行以下单条命令初始化迁移表（或在 D1 控制台 Console 粘贴 `migrations/0001_feedback.sql` 内容执行）：
   ```bash
   npx wrangler d1 execute gls-feedback --file=migrations/0001_feedback.sql
   ```

---

## 步骤二：配置服务端环境变量 (Secrets)

在 Pages 项目的 **Settings** → **Environment variables** → **Production** 中添加以下变量：

1. **`FEEDBACK_WEBHOOK_URL`**（敏感加密）：
   - 类型选择 **Secret**（加密存储）。
   - 填入接收通知的 Webhook 完整地址（支持飞书、企业微信、钉钉群机器人 Webhook）。
   - 服务端将在收到反馈时自动组装并由服务器向该地址 POST 消息，浏览器前端绝不接触此 URL。
2. **`TURNSTILE_SECRET`**（可选，防刷）：
   - 若启用了 Cloudflare Turnstile，在此填入 Turnstile 对应密钥（Secret Key）。若未配置，服务端将自动跳过校验并保持正常服务。

---

## 步骤三：公开配置项（若需外部第三方表单兜底）

若需要第三方表单工具（如 Tally、Google Forms）作为备用兜底入口：
1. 打开仓库文件 `content/site.json`。
2. 在 `feedbackFormUrl` 填入您的表单公开链接（例如 `"https://tally.so/r/..."`）。
3. 填入后重新构建，前端反馈栏右侧将自动渲染 `在线填写需求表单 ↗` 按钮及隐私合规说明；留空则完全不显示。

---

## 步骤四：重新部署生效

完成上述后台绑定与 Secret 配置后，在 Cloudflare Pages 项目控制台点击 **Deployments** → 最新一次部署旁的 **Retry deployment**（或本地提交一次 Git Commit 触发自动构建）即可生效。

---

## 安全警示与提醒 (Security & Privacy Alert)

- **历史 Git 提交排查提醒**：此前在历史提交中曾短暂提交过一个个人联系邮箱。建议您更换该联系方式或在必要时重写/清理敏感历史记录。当前构建产物已彻底实现零邮箱与零 Webhook 暴露。
