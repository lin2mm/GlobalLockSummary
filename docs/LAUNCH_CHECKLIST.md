# GlobalLockSummary 上线前系统门禁检查表 (Launch Checklist)

| 门禁层级 | 检查项与要求 | 状态 | 执行命令 / 自动化门禁 |
| :--- | :--- | :--- | :--- |
| **1. 构建门禁** | 全站 433 个 HTML 页面成功生成，`<meta name="build">` 与提交 SHA 匹配 | **PASS** | `node build.mjs` |
| **2. 内容门禁** | 全局唯一 H1；零残留占位符；零 `undefined` / `[object` / `NaN` / `{{`；英文页零 CJK | **PASS** | `tests/no-duplicate-h1.test.mjs`, `tests/no-undefined-or-objects.test.mjs`, `tests/no-cjk-in-english.test.mjs` |
| **3. 一致性门禁** | 首页 7 步路径与 `content/site.json` 一致；顶栏计数由数据驱动；非欧 5 大板块折入 `<details>` | **PASS** | `tests/home-consistency.test.mjs`, `tests/dynamic-nav-counter.test.mjs` |
| **4. 链接门禁** | 站内与外链均具备安全隔离属性；同页锚点保留；无障碍名称完整保留可见文字 | **PASS** | `tests/links-target-verify.test.mjs`, `tests/accessible-name-guard.test.mjs` |
| **5. 可访问性门禁** | 静态表头高对比度（17.85:1 ≥ 4.5:1）；提供视觉隐藏无障碍类 `.visually-hidden` | **PASS** | `tests/contrast-and-style-eval.test.mjs` |
| **6. 硬件与资产** | 自绘 SVG 与工程图谱资产完备性扫描 | **PASS** | `tests/audit-full-verification.test.mjs` |
| **7. 隐私与安全门禁** | 无公网敏感凭据与邮箱泄漏；严禁输出 `docs/` 或 `assets/downloads/` 到公网 | **PASS** | `tests/no-private-output.test.mjs` |
| **8. 外部链接门禁** | 外部评测与引用图片源核实，离线环境下记录于 `docs/LINK_CHECK.csv` | **PASS** | `node tools/check_links.mjs` |
