# 📊 E-Commerce Traffic Intelligence: End-to-End Web Analytics Pipeline

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.0-150458?style=flat-square&logo=pandas)](https://pandas.pydata.org)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?style=flat-square&logo=jupyter)](https://jupyter.org)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen?style=flat-square)]()

---

## Overview

A complete, end-to-end data analytics project that simulates a real-world e-commerce web analytics workflow. The project covers data engineering, exploratory analysis, and business-focused visualisation to answer the question every digital marketing team faces: **where should we invest to grow revenue?**

The dataset models 1,000 sessions across 12 months, 12 traffic sources, 17 countries, and 17 landing pages — structured to reflect real-world distributions seen in tools like Google Analytics and Adobe Analytics.

---

## Business Problem

> A mid-size e-commerce company is spending across multiple digital channels but cannot determine which sources drive revenue, why mobile conversion rates are low, or which months to prioritise for campaign investment.

**This project answers:**
- Which traffic channels generate the highest revenue and conversion rates?
- Which device type has the worst engagement, and why does it matter?
- Which landing pages convert best — and which ones waste traffic?
- When should the company concentrate ad spend?
- What are the top 5 actions the business should take right now?

---

## Dataset Features

| Column | Type | Description |
|--------|------|-------------|
| `date` | Date | Session date (Jan–Dec 2025) |
| `traffic_source` | Categorical | Origin channel (google, facebook, email, etc.) |
| `medium` | Categorical | Marketing medium (cpc, organic, social, email) |
| `device_type` | Categorical | mobile / desktop / tablet |
| `country` | Categorical | 17 countries, US-weighted distribution |
| `landing_page` | Categorical | 17 distinct entry pages |
| `sessions` | Integer | Number of visits per record |
| `page_views` | Integer | Total pages viewed (1.5x–5x sessions) |
| `bounce_rate` | Float | % single-page sessions (contextually correlated) |
| `avg_session_duration` | Float | Seconds on site (inversely tied to bounce rate) |
| `conversions` | Integer | Completed purchases |
| `revenue` | Float | USD revenue (category-aware order values) |

**Dataset stats:** 97,959 sessions · $507,518 total revenue · 4.05% overall conversion rate

---

## Tools & Technologies

| Category | Tool |
|----------|------|
| Language | Python 3.10+ |
| Data Manipulation | Pandas, NumPy |
| Visualisation | Matplotlib, Seaborn |
| Environment | Jupyter Notebook |
| Data Generation | Custom Python script with weighted distributions |
| Version Management | nbformat (programmatic notebook generation) |

---

## Analyses Performed

### Phase 2 — EDA & Data Cleaning
- Shape, dtype, and null value inspection
- Duplicate detection and removal
- Text normalisation (strip, lowercase)
- Numeric range validation (bounce rate 0–100, non-negative values)
- `date` → `datetime` conversion with month/day-of-week feature extraction
- Descriptive statistics and categorical value counts
- First/last row previews

### Phase 3 — Business Analysis
| # | Analysis | Business Question |
|---|----------|-------------------|
| 1 | Revenue by Traffic Source | Where does money come from? |
| 2 | Conversion Rate by Source | Which channel sends buyers? |
| 3 | Bounce Rate by Device | Where are we losing users? |
| 4 | Monthly Sessions + Revenue Trend | When should we spend more? |
| 5 | Top 10 Landing Pages by Sessions | What do users enter through? |
| 6 | Top 10 Landing Pages by Conversions | What actually sells? |
| 7 | Revenue by Country | Where are our best markets? |
| 8 | Sessions by Day of Week | When is our audience active? |
| 9 | Correlation Heatmap | How do metrics relate? |
| 10 | Bounce Rate vs Conversions Scatter | Does engagement predict revenue? |

---

## Major Insights

1. **Google drives the highest revenue** — organic + CPC combined makes it the dominant channel by both sessions and revenue.
2. **Mobile bounce rate is ~6pp higher than desktop** — a direct drag on conversion volume given mobile's 50% traffic share.
3. **Cart and checkout pages convert at 10–35%** — far outperforming blog pages (0.5–2.5%), confirming intent-based pages need maximum traffic.
4. **Revenue and session peaks can diverge by month** — high traffic periods don't automatically mean high revenue without the right offer.
5. **Bounce rate and conversions are negatively correlated (r ≈ −0.3)** — reducing bounce is a measurable path to revenue growth.

---

## Business Recommendations

| Priority | Recommendation | Expected Impact |
|----------|---------------|-----------------|
| 🔴 High | Invest 20–30% more in top-revenue traffic source | Direct revenue uplift |
| 🔴 High | Audit mobile UX: speed, CTA size, checkout flow | Recover lost mobile conversions |
| 🟡 Medium | Drive paid traffic to highest-converting landing pages | Improve ROAS |
| 🟡 Medium | Launch campaigns 6 weeks before peak revenue month | Lower CPM, higher reach |
| 🟢 Low | Add social proof + exit-intent offers on high-traffic/low-CVR pages | Incremental lift |

---

## Screenshots

> _Open notebooks in Jupyter to view all rendered charts. Screenshots can be exported via `File → Save and Export Notebook As → HTML`._

| Chart | Notebook | Cell |
|-------|----------|------|
| Revenue by Traffic Source | `phase3_analysis.ipynb` | Cell 2 |
| Conversion Rate by Source | `phase3_analysis.ipynb` | Cell 3 |
| Bounce Rate by Device | `phase3_analysis.ipynb` | Cell 4 |
| Monthly Trend (Dual Axis) | `phase3_analysis.ipynb` | Cell 5 |
| Correlation Heatmap | `phase3_analysis.ipynb` | Cell 10 |

---

## How to Run

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn jupyter nbformat
```

### Step 1 — Regenerate Dataset (optional)
```bash
python3 scripts/generate_dataset.py
```

### Step 2 — Run Phase 2 (EDA & Cleaning)
```bash
jupyter notebook notebooks/website_analysis.ipynb
```

### Step 3 — Run Phase 3 (Business Analysis)
```bash
jupyter notebook notebooks/phase3_analysis.ipynb
```

### Step 4 — Execute all cells
`Kernel → Restart & Run All`

---

## Folder Structure

```
Website Traffic Analysis Project/
│
├── README.md                          ← You are here
│
├── data/
│   └── raw/
│       └── website_traffic.csv        ← 1,000-row dataset
│
├── notebooks/
│   ├── website_analysis.ipynb         ← Phase 2: EDA & Cleaning
│   └── phase3_analysis.ipynb          ← Phase 3: Business Analysis
│
├── scripts/
│   ├── generate_dataset.py            ← Dataset generator
│   └── generate_phase3_notebook.py    ← Notebook generator
│
└── reports/
    └── figures/                       ← Export charts here
```

---

## Resume Value

**What this project demonstrates:**

- ✅ End-to-end data pipeline ownership (generation → cleaning → analysis → insight)
- ✅ Business-context thinking — every chart answers a real commercial question
- ✅ Python proficiency: Pandas, Matplotlib, Seaborn, NumPy, nbformat
- ✅ Data cleaning and validation best practices
- ✅ Correlation analysis and statistical interpretation
- ✅ Ability to translate data findings into actionable business recommendations
- ✅ Professional project structuring and documentation

**Suitable for roles:** Data Analyst · Business Analyst · Marketing Analyst · Product Analyst · Data Science (entry-level)

---

## Project Status

| Phase | Description | Status |
|-------|-------------|--------|
| 1 | Dataset Creation & Engineering | ✅ Complete |
| 2 | EDA & Data Cleaning | ✅ Complete |
| 3 | Advanced Business Analysis | ✅ Complete |
| 4 | Professional Packaging | ✅ Complete |

---

*Built with Python · Analysed with Pandas & Seaborn · Documented for portfolio use*
