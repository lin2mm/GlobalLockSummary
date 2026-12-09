# docs/s11-t2-publish-scope.md: 内部文档与发布范围核查记录 (S11-T2)

本文档记录针对 GlobalLockSummary 静态构建系统中 `docs/` 与 `assets/downloads/` 的发布范围排查、代码实现核验与依赖分析。

---

## 一、构建脚本中的复制与隐私排除机制

在 `build.mjs` 中对静态资源与内部文档的复制及清理逻辑如下：

### 1. 源码定义与行号（真实代码提取）
- **第 35 行**：
  ```javascript
  const PRIVATE_PUBLISH_PATHS = ['docs', join('assets', 'downloads')];
  ```
- **第 2350~2354 行**（静态资源复制）：
  ```javascript
  // 4. Static assets --------------------------------------------------
  cpSync(join(ROOT, 'assets'), join(OUT, 'assets'), { recursive: true });
  if (existsSync(join(ROOT, 'docs'))) {
    cpSync(join(ROOT, 'docs'), join(OUT, 'docs'), { recursive: true });
  }
  if (existsSync(join(ROOT, 'public'))) cpSync(join(ROOT, 'public'), OUT, { recursive: true });
  ```
- **第 2380~2390 行**（隐私与内部文档强制物理清除门禁）：
  ```javascript
  // Privacy guard: Ensure internal docs and downloadable raw specifications are never published
  for (const relPath of PRIVATE_PUBLISH_PATHS) {
    const target = join(OUT, relPath);
    if (existsSync(target)) {
      rmSync(target, { recursive: true, force: true });
    }
    if (existsSync(target)) {
      throw new Error(`[Privacy Guard] Failed to remove private path from build output: ${relPath}`);
    }
  }
  ```

### 2. 机制核查结论
构建脚本第 2351 行虽先尝试复制 `docs/`，但在构建收尾阶段（第 2380~2390 行），**`PRIVATE_PUBLISH_PATHS` 中的 `docs` 与 `assets/downloads` 会被强制 `rmSync` 彻底删除**。
在 `_site` 最终产物中实测：
- `_site/docs`：**不存在**（已被清除）
- `_site/assets/downloads`：**不存在**（已被清除）

---

## 二、页面内部链接依赖核查

1. **对 `/docs/` 的全站链接搜索**：
   - 在 `content/` Markdown 源文件、`src/` 模板脚本、`build.mjs` 以及生成的 `_site/` 全部 469 个 HTML 文件中检索 `href="...docs/..."`。
   - **核验结果**：**没有任何面向用户的 HTML 页面或站内超链接指向 `/docs/` 或 `docs/*.md`**。
2. **对 `/assets/downloads/` 的全站链接搜索**：
   - 检索 `assets/downloads`。
   - **核验结果**：**全站页面没有任何链接引用或提供 `/assets/downloads/` 下载链接**。
3. **核查结论与处置建议**：
   - 目前构建脚本尾部的 Privacy Guard 已经完美实现了对 `docs/` 与 `assets/downloads/` 的隔离防泄漏保护。
   - `build.mjs` 第 2351 行的复制实际上是冗余操作（先复制后删除），但在未征得用户明确指令前，遵循“不修改未受指令文件”的安全原则，保持 `build.mjs` 现状不动，由已生效的 Privacy Guard 确保隐私文档不随站公开发布。

---

## 三、文件清单与“竞品”术语状态记录

| 目录/路径 | 包含文件说明 | 最终是否发布至 _site | 是否含“竞品”字样 | 是否被站内链接 |
| :--- | :--- | :---: | :---: | :---: |
| **`assets/downloads/`** | `01_METHODOLOGY_AND_CONTEXT_MEMORY.md` 等内部研发备忘录 | **否** (Privacy Guard 删除) | **否** (已在 S11-T2 完成替换) | 否 |
| **`assets/img/competitors/own/`** | `README.md` (团队实拍图说明) | **是** (位于 assets/) | **否** (已在 S11-T2 完成替换) | 否 |
| **`content/`** | 全站所有 Markdown、JSON 与 TXT 生产数据源 | **是** (转换为 HTML/JSON) | **否** (面向用户可见文字全部清除) | 是 |
| **`docs/LAUNCH_AUDIT/`** | 历史审计快照文件 (CSV、TXT 等) | **否** (Privacy Guard 删除) | 是 (历史静态文本快照) | 否 |
| **`docs/` (其余根文档)** | 内部架构备忘、审计记录与决策文档 | **否** (Privacy Guard 删除) | 是 (历史过程事实记录) | 否 |
| **`public/s10-layout/`** | S10 阶段冻结的原型页面与样式 | **是** (供评审核对，待 S11-R4 清理) | 是 (S10 原型归档历史保留) | 否 (首页无入口) |
