import re

# 1. Update assets/css/site.css to add Stage 1 vs Stage 2/3 hierarchy classes and variables
with open("assets/css/site.css", "r", encoding="utf-8") as f:
    css = f.read()

stage_css = """
/* Phase 1: Visual Priority & Color System (WCAG AA Compliant) */
:root {
  --stage1-text: #0f172a;
  --stage1-heading: #0b1d47;
  --stage1-bg: #ffffff;
  --stage1-border: #cbd5e1;
  --stage1-icon: #0284c7;
  --stage1-badge-bg: #eff6ff;
  --stage1-badge-text: #1d4ed8;

  /* Stage 2 & 3: Muted but WCAG AA compliant (contrast ratio >= 4.5:1) */
  --stage23-text: #475569;
  --stage23-heading: #334155;
  --stage23-bg: #f8fafc;
  --stage23-border: #e2e8f0;
  --stage23-icon: #64748b;
  --stage23-badge-bg: #f1f5f9;
  --stage23-badge-text: #475569;
}

.stage-card--primary {
  background: var(--stage1-bg);
  border: 1.5px solid var(--stage1-border);
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

.stage-card--primary:hover {
  border-color: #0284c7;
  box-shadow: 0 10px 15px -3px rgba(2, 132, 199, 0.1);
}

.stage-card--muted {
  background: var(--stage23-bg);
  border: 1px solid var(--stage23-border);
  opacity: 0.88;
}

.stage-card--muted:hover {
  opacity: 1;
  border-color: #cbd5e1;
}

.stage-badge--future {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-size: 0.70rem;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 4px;
  background: var(--stage23-badge-bg);
  color: var(--stage23-badge-text);
  border: 1px solid var(--stage23-border);
  text-transform: uppercase;
}

.task-entry-banner {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 16px;
  margin: 20px 0 32px;
}

.task-entry-card {
  padding: 16px 20px;
  border-radius: 8px;
  border: 1.5px solid #cbd5e1;
  background: #ffffff;
  text-decoration: none;
  transition: all 0.2s ease;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.task-entry-card:hover {
  border-color: #0284c7;
  transform: translateY(-2px);
  box-shadow: 0 8px 16px -4px rgba(2, 132, 199, 0.15);
}
"""

if "stage-card--primary" not in css:
    css = css + "\n" + stage_css
    with open("assets/css/site.css", "w", encoding="utf-8") as f:
        f.write(css)
    print("Injected Phase 1 Stage classes into assets/css/site.css")

# 2. Add Task Entry Points & Visual Hierarchy into Homepages
# zh/index.md and en/index.md
task_section_zh = """
<!-- Phase 1: 3 Task Entry Points (认我的锁 · 量我的锁 · 设计我的改装) -->
<div class="task-entry-banner" role="region" aria-label="核心任务快捷入口">
  <a class="task-entry-card" href="/zh/identify">
    <div>
      <div style="font-size: 0.75rem; font-weight: 700; color: #0284c7; text-transform: uppercase; margin-bottom: 4px;">Task A · 认我的锁</div>
      <div style="font-size: 1.05rem; font-weight: 800; color: #0b1d47; margin-bottom: 6px;">快速识别现有机械锁型 →</div>
      <p style="margin: 0; font-size: 0.85rem; color: #475569; line-height: 1.5;">通过插芯、锁体、锁芯形状与钥匙特征，5步判断所属国家标准与锁族。</p>
    </div>
  </a>

  <a class="task-entry-card" href="/zh/measure">
    <div>
      <div style="font-size: 0.75rem; font-weight: 700; color: #0284c7; text-transform: uppercase; margin-bottom: 4px;">Task B · 量我的锁</div>
      <div style="font-size: 1.05rem; font-weight: 800; color: #0b1d47; margin-bottom: 6px;">标准化机械尺寸测量 →</div>
      <p style="margin: 0; font-size: 0.85rem; color: #475569; line-height: 1.5;">测算背距 (Backset)、中心距 (PZ)、锁芯外凸 A/B 尺寸与门缝门厚公差。</p>
    </div>
  </a>

  <a class="task-entry-card" href="/zh/design-guide">
    <div>
      <div style="font-size: 0.75rem; font-weight: 700; color: #0284c7; text-transform: uppercase; margin-bottom: 4px;">Task C · 设计我的改装</div>
      <div style="font-size: 1.05rem; font-weight: 800; color: #0b1d47; margin-bottom: 6px;">评估免打孔智能加装 →</div>
      <p style="margin: 0; font-size: 0.85rem; color: #475569; line-height: 1.5;">核算电机扭矩、转接头匹配、租客无损固定结构与 7 步工程全景避坑。</p>
    </div>
  </a>
</div>
"""

task_section_en = """
<!-- Phase 1: 3 Task Entry Points (Identify · Measure · Design) -->
<div class="task-entry-banner" role="region" aria-label="Core Task Shortcuts">
  <a class="task-entry-card" href="/en/identify">
    <div>
      <div style="font-size: 0.75rem; font-weight: 700; color: #0284c7; text-transform: uppercase; margin-bottom: 4px;">Task A · Identify My Lock</div>
      <div style="font-size: 1.05rem; font-weight: 800; color: #0b1d47; margin-bottom: 6px;">Identify Mechanical Lock Type →</div>
      <p style="margin: 0; font-size: 0.85rem; color: #475569; line-height: 1.5;">Classify profile cylinder, mortise case, keyway type and regional lock family in 5 steps.</p>
    </div>
  </a>

  <a class="task-entry-card" href="/en/measure">
    <div>
      <div style="font-size: 0.75rem; font-weight: 700; color: #0284c7; text-transform: uppercase; margin-bottom: 4px;">Task B · Measure My Lock</div>
      <div style="font-size: 1.05rem; font-weight: 800; color: #0b1d47; margin-bottom: 6px;">Standard Mechanical Dimensions →</div>
      <p style="margin: 0; font-size: 0.85rem; color: #475569; line-height: 1.5;">Measure Backset, PZ Centre Distance, Cylinder A/B extension, door gap and door thickness.</p>
    </div>
  </a>

  <a class="task-entry-card" href="/en/design-guide">
    <div>
      <div style="font-size: 0.75rem; font-weight: 700; color: #0284c7; text-transform: uppercase; margin-bottom: 4px;">Task C · Design My Retrofit</div>
      <div style="font-size: 1.05rem; font-weight: 800; color: #0b1d47; margin-bottom: 6px;">Retrofit Compatibility &amp; Motor →</div>
      <p style="margin: 0; font-size: 0.85rem; color: #475569; line-height: 1.5;">Verify clamp adapters, required operating torque, battery life, and 7-step engineering flow.</p>
    </div>
  </a>
</div>
"""

with open("content/pages/zh/index.md", "r", encoding="utf-8") as f:
    zh_home = f.read()
if "Task A · 认我的锁" not in zh_home:
    # insert right before ## 研发闭环流程 or first h2
    zh_home = re.sub(r"(<h2|## )", task_section_zh + "\n\\1", zh_home, count=1)
    with open("content/pages/zh/index.md", "w", encoding="utf-8") as f:
        f.write(zh_home)
    print("Injected 3 Task Entry Points into content/pages/zh/index.md")

with open("content/pages/en/index.md", "r", encoding="utf-8") as f:
    en_home = f.read()
if "Task A · Identify My Lock" not in en_home:
    en_home = re.sub(r"(<h2|## )", task_section_en + "\n\\1", en_home, count=1)
    with open("content/pages/en/index.md", "w", encoding="utf-8") as f:
        f.write(en_home)
    print("Injected 3 Task Entry Points into content/pages/en/index.md")
