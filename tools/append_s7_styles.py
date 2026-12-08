css_append = """
/* ==========================================================================
   S7 Clean Design System & Global Layout Framework
   ========================================================================== */

/* Design Tokens & CSS Variables */
:root {
  --color-primary: #1d4ed8;
  --color-primary-dark: #0B1D47;
  --color-primary-light: #eff6ff;
  --color-text: #0f172a;
  --color-text-muted: #475569;
  --color-bg: #ffffff;
  --color-bg-subtle: #f8fafc;
  --color-border: #cbd5e1;
  --color-border-subtle: #e2e8f0;
  
  --status-verified-text: #166534;
  --status-verified-bg: #dcfce7;
  --status-pending-text: #854d0e;
  --status-pending-bg: #fef9c3;
  --status-risk-text: #991b1b;
  --status-risk-bg: #fee2e2;
  --status-unacquired-text: #334155;
  --status-unacquired-bg: #e2e8f0;
  
  --radius-card: 8px;
  --radius-btn: 6px;
  --max-width: 74rem;
}

/* Base Component: Card */
.ui-card {
  background: var(--color-bg);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-card);
  padding: 1.25rem;
  box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
  transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
}

.ui-card:hover {
  border-color: var(--color-primary);
  box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08);
  transform: translateY(-2px);
}

/* Base Component: Buttons */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  padding: 0.625rem 1.125rem;
  font-size: 0.9rem;
  font-weight: 700;
  border-radius: var(--radius-btn);
  text-decoration: none;
  cursor: pointer;
  transition: all 0.2s ease;
  line-height: 1.3;
}

.btn-primary {
  background: var(--color-primary);
  color: #ffffff !important;
  border: 1px solid var(--color-primary);
}

.btn-primary:hover {
  background: var(--color-primary-dark);
  border-color: var(--color-primary-dark);
}

.btn-secondary {
  background: var(--color-bg-subtle);
  color: var(--color-text) !important;
  border: 1px solid var(--color-border);
}

.btn-secondary:hover {
  background: #ffffff;
  border-color: var(--color-primary);
  color: var(--color-primary) !important;
}

.btn-text {
  background: transparent;
  color: var(--color-primary) !important;
  border: none;
  padding: 0;
  text-decoration: underline;
}

/* Badges */
.badge {
  display: inline-flex;
  align-items: center;
  padding: 0.2rem 0.55rem;
  font-size: 0.75rem;
  font-weight: 700;
  border-radius: 4px;
  white-space: nowrap;
}

.badge--verified {
  background: var(--status-verified-bg);
  color: var(--status-verified-text);
  border: 1px solid #bbf7d0;
}

.badge--pending {
  background: var(--status-pending-bg);
  color: var(--status-pending-text);
  border: 1px solid #fef08a;
}

.badge--hypo {
  background: #eff6ff;
  color: #1e40af;
  border: 1px solid #bfdbfe;
}

.badge--unacquired {
  background: var(--status-unacquired-bg);
  color: var(--status-unacquired-text);
  border: 1px solid var(--color-border);
}

/* 1. Hero Section */
.home-hero-header {
  margin: 1rem 0 2rem;
  padding-bottom: 1.5rem;
  border-bottom: 1px solid var(--color-border-subtle);
}

.home-hero-title {
  font-size: 2rem;
  font-weight: 800;
  color: var(--color-primary-dark);
  line-height: 1.25;
  letter-spacing: -0.02em;
  margin: 0 0 0.75rem;
}

.home-hero-desc {
  font-size: 1rem;
  color: var(--color-text-muted);
  line-height: 1.6;
  margin: 0 0 1.25rem;
  max-width: 860px;
}

/* Task Chain */
.hero-task-chain {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem;
  padding: 0.75rem 1rem;
  background: var(--color-bg-subtle);
  border: 1px solid var(--color-border-subtle);
  border-radius: 6px;
  font-size: 0.82rem;
}

.task-chain-node {
  color: var(--color-primary);
  font-weight: 700;
  text-decoration: none;
}

.task-chain-node:hover {
  text-decoration: underline;
}

.task-chain-arrow {
  color: var(--color-text-muted);
  font-weight: bold;
}

/* 2. Common Home Section */
.home-section {
  margin: 2.25rem 0;
}

.home-section-title {
  font-size: 1.35rem;
  font-weight: 800;
  color: var(--color-primary-dark);
  letter-spacing: -0.01em;
  margin: 0 0 0.5rem;
}

.home-section-desc {
  font-size: 0.92rem;
  color: var(--color-text-muted);
  line-height: 1.5;
  margin: 0 0 1.25rem;
}

/* 3. Three Task Portals */
.task-card-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.25rem;
}

@media (max-width: 900px) {
  .task-card-grid {
    grid-template-columns: 1fr;
  }
}

.task-card {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background: var(--color-bg);
}

.task-card-tag {
  display: block;
  font-size: 0.72rem;
  font-weight: 700;
  color: var(--color-primary);
  text-transform: uppercase;
  margin-bottom: 0.5rem;
}

.task-card-title {
  font-size: 1.08rem;
  font-weight: 800;
  color: var(--color-text);
  margin: 0 0 0.6rem;
  line-height: 1.35;
}

.task-card-path {
  font-size: 0.82rem;
  color: var(--color-text-muted);
  line-height: 1.6;
  margin: 0 0 1.25rem;
}

.task-card-path a {
  color: var(--color-primary);
  text-decoration: underline;
}

/* 4. Home Search Bar */
.home-search-bar {
  margin: 1.5rem 0 2.5rem;
}

.search-form {
  display: flex;
  gap: 0.5rem;
  max-width: 680px;
}

.search-input {
  flex: 1;
  padding: 0.75rem 1rem;
  font-size: 0.95rem;
  border: 1.5px solid var(--color-border);
  border-radius: var(--radius-btn);
  outline: none;
  background: #ffffff;
  color: var(--color-text);
  font-family: inherit;
}

.search-input:focus {
  border-color: var(--color-primary);
  box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.15);
}

/* 5. Flow Step Bar */
.flow-step-bar {
  display: flex;
  gap: 0.5rem;
  flex-wrap: wrap;
}

.flow-step-item {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.6rem 0.9rem;
  background: var(--color-primary-dark);
  color: #ffffff !important;
  text-decoration: none;
  border-radius: var(--radius-btn);
  font-size: 0.85rem;
  font-weight: 700;
  transition: all 0.2s ease;
}

.flow-step-item:hover {
  background: var(--color-primary);
  transform: translateY(-1px);
}

.flow-step-num {
  opacity: 0.8;
  font-family: var(--mono);
}

/* 6. Regional Catalog 4x2 Grid */
.region-card-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1rem;
}

@media (max-width: 1024px) {
  .region-card-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 600px) {
  .region-card-grid {
    grid-template-columns: 1fr;
  }
}

.region-card {
  text-decoration: none;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}

.region-card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 0.5rem;
}

.region-card-flag {
  font-size: 1.25rem;
}

.region-card-count {
  font-size: 0.72rem;
  font-weight: 700;
  background: var(--color-bg-subtle);
  color: var(--color-text-muted);
  padding: 2px 6px;
  border-radius: 4px;
  border: 1px solid var(--color-border-subtle);
}

.region-card-title {
  font-size: 1rem;
  font-weight: 800;
  color: var(--color-text);
  margin: 0 0 0.5rem;
  line-height: 1.3;
}

.region-card-link {
  font-size: 0.78rem;
  font-weight: 700;
  color: var(--color-primary);
}

/* 7. Competitor Spotlight Grid */
.competitor-spotlight-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 1.25rem;
}

@media (max-width: 1024px) {
  .competitor-spotlight-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 600px) {
  .competitor-spotlight-grid {
    grid-template-columns: 1fr;
  }
}

.competitor-spotlight-card {
  display: flex;
  flex-direction: column;
}

.competitor-spotlight-media {
  height: 180px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--color-bg-subtle);
  border-radius: 6px;
  margin-bottom: 0.75rem;
  overflow: hidden;
}

.competitor-spotlight-media img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
}

.competitor-spotlight-body {
  display: flex;
  flex-direction: column;
  flex: 1;
  justify-content: space-between;
}

.competitor-spotlight-title {
  font-size: 1rem;
  font-weight: 800;
  color: var(--color-text);
  margin: 0 0 0.4rem;
}

.competitor-spotlight-spec {
  font-size: 0.8rem;
  color: var(--color-text-muted);
  line-height: 1.45;
  margin: 0 0 0.85rem;
}

.section-footer-cta {
  margin-top: 1.25rem;
  text-align: center;
}

/* 8. Confidence Badges Bar */
.confidence-badges-bar {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
  background: var(--color-bg-subtle);
  padding: 1.25rem;
  border-radius: var(--radius-card);
  border: 1px solid var(--color-border-subtle);
}

@media (max-width: 768px) {
  .confidence-badges-bar {
    grid-template-columns: 1fr;
  }
}

.confidence-badge-item {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
}

.confidence-desc {
  font-size: 0.82rem;
  color: var(--color-text-muted);
  line-height: 1.45;
}
"""

with open("assets/css/site.css", "r", encoding="utf-8") as f:
    c = f.read()

if "S7 Clean Design System" not in c:
    c += "\n" + css_append
    with open("assets/css/site.css", "w", encoding="utf-8") as f:
        f.write(c)
    print("Appended S7 CSS styling to assets/css/site.css")
else:
    print("S7 CSS styling already present.")
