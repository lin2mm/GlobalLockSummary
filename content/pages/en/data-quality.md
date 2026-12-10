---
title: Data Quality Audit & Findings Ledger (Data Quality)
description: Comprehensive audit ledger tracking data findings, evidence sources, corrective actions, and rectification status.
---

# Data Quality Audit & Findings Ledger

This ledger documents data quality findings across the repository, investigation evidence, recommended actions, and rectification status.

---

## 1. Audit Findings & Rectification Ledger

| Finding ID | Affected Record / Module | Defect Description | Investigation Evidence | Recommended Action | Rectification Status |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **FIND-01** | `gallery.json` (US-27 & US-28) | Duplication / identical specs | Primary source data not yet obtained | Mark as "Pending: identical specs, source unverified" | **Updated Notice** |
| **FIND-02** | `gallery.json` (75 records) | Uniform placeholder requiredTorque `≥ 1.2 N·m` | Early prototype residue | Suppress frontend display and mark Unacquired | **Decoupled** |
| **FIND-03** | `competitors.json` (SwitchBot Lock Pro) | Claimed torque ≥1.6 N·m without primary test | Retailer claims 20 kgf·cm without report | Downgrade to "Unacquired", retailer claim pending | **Downgraded** |
| **FIND-04** | `competitors.json` (LOQED, Yale, Tedee) | Labeled "Official" but unverified in sandbox | Primary source data not yet obtained | Downgrade confidence to B, mark pending verify | **Downgraded** |
| **FIND-05** | `image_sources.json` (Schematics) | Labeled "FCC filing" with legacy ID | Legacy ID was not primary source | Scrub legacy ID, label "Site Diagram", add watermark | **Sanitized** |
| **FIND-06** | `fetch_photos.sh` (Fetch scripts) | Contained speculative external URLs | Primary source data not yet obtained, deadlink risk | Scrub speculative URLs, switch to offline manifest | **Sanitized** |
| **FIND-07** | `torque-current-estimate.md` (Tables) | Table A has 10 hypotheses, Table B has 6 non-official | Lacks external physical bench data | Align Table C ratios strictly to display "Pending" | **Aligned** |
| **FIND-08** | Frame module energy formula (Q_day) | Product of mA and ms not divided by 3,600,000 | Dimensional physics mA × ms = μC | Log into Backlog (TSK-01) for Stage 4 execution | **Logged Backlog** |
