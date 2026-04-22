# E-Commerce Traffic Intelligence: Web Analytics Pipeline
## Project Report

**Author:** Data Analytics Project
**Date:** April 2026
**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook

---

## 1. Objective

To analyse 12 months of e-commerce website traffic data across multiple channels, devices, and geographies — and produce actionable business recommendations that directly impact revenue and conversion performance.

---

## 2. Dataset

A programmatically generated dataset of **1,000 records** modelling real-world e-commerce traffic patterns.

| Metric | Value |
|--------|-------|
| Total Sessions | 97,959 |
| Total Page Views | 278,920 |
| Total Conversions | 3,966 |
| Total Revenue | $507,518.85 |
| Overall Conversion Rate | 4.05% |
| Date Range | Jan 2025 – Dec 2025 |
| Traffic Sources | 12 |
| Countries | 17 |
| Landing Pages | 17 |

Columns: `date`, `traffic_source`, `medium`, `device_type`, `country`, `landing_page`, `sessions`, `page_views`, `bounce_rate`, `avg_session_duration`, `conversions`, `revenue`

---

## 3. Methodology

**Phase 1 — Data Engineering**
Generated synthetic data using weighted distributions to replicate real e-commerce behaviour. Conversion rates, bounce rates, and revenue were contextually correlated (not random) across device types, landing pages, and traffic sources.

**Phase 2 — EDA & Cleaning**
Validated null values (none found), removed duplicates, standardised text columns, validated numeric ranges, converted date column to datetime, and extracted temporal features (month, day of week).

**Phase 3 — Business Analysis**
Produced 10 business-focused visualisations with interpretations and action items. Key techniques: grouped aggregation, dual-axis time series, Pearson correlation, distribution analysis via boxplots, and regression trend lines on scatter plots.

---

## 4. Key Findings

**Channel Performance**
- Google is the highest-revenue traffic source, confirming search intent drives commercial outcomes.
- Email has the highest conversion rate relative to session volume — a high-ROI, underleveraged channel.
- Social channels (Facebook, TikTok, Instagram) bring volume but underperform on conversion rate.

**Device Behaviour**
- Mobile accounts for 50% of sessions but has the highest average bounce rate (~6pp above desktop).
- Desktop users generate disproportionately higher revenue per session.
- Mobile UX is the single largest addressable conversion gap.

**Landing Page Performance**
- Cart and checkout pages convert at 10–35% — intent-based pages require maximum traffic prioritisation.
- Blog pages have the highest bounce rate (55–85%) and lowest conversion, serving awareness rather than acquisition.
- The homepage drives the most sessions but is not the top converting page.

**Temporal Patterns**
- Revenue and session peaks do not always align month-to-month, indicating conversion rate fluctuations tied to offer strength.
- Weekday traffic outperforms weekends in session volume — suggesting a B2C audience active during commutes/work hours.

**Metric Relationships**
- Bounce rate and conversions show a negative correlation (r ≈ −0.3): reducing bounce rate is a measurable revenue lever.
- Sessions and revenue are strongly positively correlated — traffic quality and volume both matter.

---

## 5. Business Recommendations

| # | Recommendation | Rationale |
|---|---------------|-----------|
| 1 | Increase budget for top-revenue traffic source by 20–30% | Highest confirmed revenue ROI |
| 2 | Prioritise mobile page speed and UX audit | 50% of traffic, highest bounce rate |
| 3 | Run A/B tests on high-traffic, low-conversion landing pages | Recover sessions that don't convert |
| 4 | Scale email campaigns — highest CVR, lowest cost | Under-invested high-ROI channel |
| 5 | Pre-invest ad spend 6 weeks before peak revenue month | Lower CPM, higher campaign reach |

---

## 6. Technical Skills Demonstrated

- Python (Pandas, NumPy, Matplotlib, Seaborn, nbformat)
- Data cleaning and validation pipeline
- Exploratory data analysis
- Business-focused visualisation (dual-axis, heatmaps, scatter regression)
- Statistical interpretation (Pearson correlation)
- End-to-end project structuring and documentation

---

## 7. Conclusion

This project demonstrates the complete data analyst workflow — from raw data to boardroom-ready recommendations. The findings provide a clear, evidence-based roadmap for a digital marketing team to allocate budget more effectively, fix measurable UX gaps, and prioritise the highest-ROI actions for revenue growth.

---

*Report generated from `notebooks/phase3_analysis.ipynb` | Dataset: `data/raw/website_traffic.csv`*
