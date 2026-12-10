# 全球门锁行业知识底座 · 资料可信度与工程假设视觉规范

本文档记录 GlobalLockSummary 平台对**「工程假设 · 待核实」**及全站资料可信度体系的呈现规范与工程约束。

---

## 1. 语义定义与边界

- **工程假设 · 待核实 (Engineering Hypothesis · Pending Verification)**：
  - **核心语义**：有工程依据的推测，但尚未经过充分测量、计算或实测验证，不应当作已确认参数或兼容性结论。
- **与全站可信度类别的边界（仅限颜色类别）**：
  1. **官方资料**：绿色（真实类名 `.badge--verified`，`background: var(--status-verified-bg); color: var(--status-verified-text); border: 1px solid #bbf7d0;`；或顶层基线 `background: var(--ok-bg); color: var(--ok);`）；
  2. **二手参考**：黄色（真实类名 `.badge--pending`，`background: var(--status-pending-bg); color: var(--status-pending-text); border: 1px solid #fef08a;`）；
  3. **工程假设**：真实类名 `.badge--hypo`（`background: #eff6ff; color: #1e40af; border: 1px solid #bfdbfe;`）与规范卡片 `.trust-hypothesis`（`background: #f0f4f8; border: 1.5px dashed #64748b;`）；
  4. **未获取信息**：灰色（真实类名 `.badge--unacquired`，`background: var(--status-unacquired-bg); color: var(--status-unacquired-text); border: 1px solid var(--color-border);`）；
  5. **操作与交互类链接 (CTAs)**：独立使用深蓝色，不混淆操作入口与置信度状态。
- **不可仅凭颜色区分**：边框与状态文字必须同时出现，禁止单纯靠颜色传递可信度状态。

---

## 2. 状态文字与默认说明规范

- **状态文字**：必须固定为完整的 `工程假设 · 待核实`，严禁缩写或改写。
- **默认说明文字**：根据现有结构推测，实际参数需要测量或测试确认。

---

## 3. CSS 组件类名、属性与对比度核算

全站通过统一前缀 `.trust-hypothesis` 提供样式定义，具体规则声明于 `assets/css/site.css`：

### 3.1 真实 CSS 规则声明依据
- `.trust-hypothesis`（`assets/css/site.css`）：
  - `background: #f0f4f8;`
  - `border: 1.5px dashed #64748b;`
  - `border-radius: 6px;`
  - `padding: 1rem 1.25rem;`
  - `box-sizing: border-box;`
- `.trust-hypothesis__status`（`assets/css/site.css`）：
  - `color: #1e3a8a;`
  - `background: #e2e8f0;`
  - `border: 1px solid #64748b;`
  - `font-size: 0.75rem;`（当前声明为 0.75rem；根字号 16px 时相当于 12px，实际像素值待核实；是否上调至 14px 待人工预览后确认）
  - `font-weight: 700;`
- `.trust-hypothesis__title`（`assets/css/site.css`）：
  - `color: #0f2347;`
  - `font-size: 1rem;`
  - `font-weight: 700;`
- `.trust-hypothesis__desc`（`assets/css/site.css`）：
  - `color: #334155;`
  - `font-size: 0.88rem;`

### 3.2 色值与无障碍对比度复算结果
基于容器声明背景色 `#f0f4f8`，对比度通过标准 WCAG 2.1 相对亮度公式计算如下：
- **标题文字 (`#0f2347` 对背景 `#f0f4f8`)**：**14.06:1**（满足正文 ≥ 4.5:1 要求）。
- **说明文字 (`#334155` 对背景 `#f0f4f8`)**：**9.37:1**（满足正文 ≥ 4.5:1 要求）。
- **虚线边框 (`#64748b` 对背景 `#f0f4f8`)**：**4.31:1**（满足 UI 边界 ≥ 3.0:1 要求）。
- **状态文字 (`#1e3a8a` 对自身底色 `#e2e8f0`)**：**8.40:1**（满足正文 ≥ 4.5:1 要求）。

---

## 4. 全站落地现状

- **中文首页现状**：当前中文首页经 grep 验证，没有“工程假设”参数提示块，首页保持原有结构，不生造内容。
- **全站置信度徽章现状**：全站现有置信度体系使用 `.badge--verified`、`.badge--pending`、`.badge--hypo` 及 `.badge--unacquired`。当前 `.badge--hypo` 在构建产物中用于 `en/index.html`（第 500 行）与 `llms-full.txt`（第 7074 行）。`.trust-hypothesis` 作为复合卡片组件规则存在于 CSS 中，供需要完整虚线卡片与状态说明的区域调用。
