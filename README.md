# Website Traffic Conversion Analytics

A practical end-to-end data analytics project built to study website performance, user behaviour, and revenue trends using Python.

The aim of this project was to approach website data the way a business or growth analyst would: understand where traffic comes from, how users interact with the site, what drives conversions, and where improvements can be made.

---

## Overview

Many businesses spend money on ads, content, and campaigns but still struggle to answer simple questions:

* Which channels are actually generating revenue?
* Why are users leaving without converting?
* Which landing pages perform best?
* When should marketing budgets be increased?
* What actions can improve overall website performance?
📊 E-Commerce Traffic Intelligence: End-to-End Web Analytics Pipeline
Python Pandas Jupyter Status

Overview
A complete, end-to-end data analytics project that simulates a real-world e-commerce web analytics workflow. The project covers data engineering, exploratory analysis, and business-focused visualisation to answer the question every digital marketing team faces: where should we invest to grow revenue?

The dataset models 1,000 sessions across 12 months, 12 traffic sources, 17 countries, and 17 landing pages — structured to reflect real-world distributions seen in tools like Google Analytics and Adobe Analytics.

Business Problem
A mid-size e-commerce company is spending across multiple digital channels but cannot determine which sources drive revenue, why mobile conversion rates are low, or which months to prioritise for campaign investment.

This project answers:

Which traffic channels generate the highest revenue and conversion rates?
Which device type has the worst engagement, and why does it matter?
Which landing pages convert best — and which ones waste traffic?
When should the company concentrate ad spend?
What are the top 5 actions the business should take right now?
Dataset Features
Column	Type	Description
date	Date	Session date (Jan–Dec 2025)
traffic_source	Categorical	Origin channel (google, facebook, email, etc.)
medium	Categorical	Marketing medium (cpc, organic, social, email)
device_type	Categorical	mobile / desktop / tablet
country	Categorical	17 countries, US-weighted distribution
landing_page	Categorical	17 distinct entry pages
sessions	Integer	Number of visits per record
page_views	Integer	Total pages viewed (1.5x–5x sessions)
bounce_rate	Float	% single-page sessions (contextually correlated)
avg_session_duration	Float	Seconds on site (inversely tied to bounce rate)
conversions	Integer	Completed purchases
revenue	Float	USD revenue (category-aware order values)
Dataset stats: 97,959 sessions · $507,518 total revenue · 4.05% overall conversion rate

Tools & Technologies
Category	Tool
Language	Python 3.10+
Data Manipulation	Pandas, NumPy
Visualisation	Matplotlib, Seaborn
Environment	Jupyter Notebook
Data Generation	Custom Python script with weighted distributions
Version Management	nbformat (programmatic notebook generation)
Analyses Performed
Phase 2 — EDA & Data Cleaning
Shape, dtype, and null value inspection
Duplicate detection and removal
Text normalisation (strip, lowercase)
Numeric range validation (bounce rate 0–100, non-negative values)
date → datetime conversion with month/day-of-week feature extraction
Descriptive statistics and categorical value counts
First/last row previews
Phase 3 — Business Analysis
#	Analysis	Business Question
1	Revenue by Traffic Source	Where does money come from?
2	Conversion Rate by Source	Which channel sends buyers?
3	Bounce Rate by Device	Where are we losing users?
4	Monthly Sessions + Revenue Trend	When should we spend more?
5	Top 10 Landing Pages by Sessions	What do users enter through?
6	Top 10 Landing Pages by Conversions	What actually sells?
7	Revenue by Country	Where are our best markets?
8	Sessions by Day of Week	When is our audience active?
9	Correlation Heatmap	How do metrics relate?
10	Bounce Rate vs Conversions Scatter	Does engagement predict revenue?
Major Insights
Google drives the highest revenue — organic + CPC combined makes it the dominant channel by both sessions and revenue.
Mobile bounce rate is ~6pp higher than desktop — a direct drag on conversion volume given mobile's 50% traffic share.
Cart and checkout pages convert at 10–35% — far outperforming blog pages (0.5–2.5%), confirming intent-based pages need maximum traffic.
Revenue and session peaks can diverge by month — high traffic periods don't automatically mean high revenue without the right offer.
Bounce rate and conversions are negatively correlated (r ≈ −0.3) — reducing bounce is a measurable path to revenue growth.
Business Recommendations
Priority	Recommendation	Expected Impact
🔴 High	Invest 20–30% more in top-revenue traffic source	Direct revenue uplift
🔴 High	Audit mobile UX: speed, CTA size, checkout flow	Recover lost mobile conversions
🟡 Medium	Drive paid traffic to highest-converting landing pages	Improve ROAS
🟡 Medium	Launch campaigns 6 weeks before peak revenue month	Lower CPM, higher reach
🟢 Low	Add social proof + exit-intent offers on high-traffic/low-CVR pages	Incremental lift
Screenshots
Open notebooks in Jupyter to view all rendered charts. Screenshots can be exported via File → Save and Export Notebook As → HTML.

Chart	Notebook	Cell
Revenue by Traffic Source	phase3_analysis.ipynb	Cell 2
Conversion Rate by Source	phase3_analysis.ipynb	Cell 3
Bounce Rate by Device	phase3_analysis.ipynb	Cell 4
Monthly Trend (Dual Axis)	phase3_analysis.ipynb	Cell 5
Correlation Heatmap	phase3_analysis.ipynb	Cell 10
How to Run
Prerequisites
pip install pandas numpy matplotlib seaborn jupyter nbformat
Step 1 — Regenerate Dataset (optional)
python3 scripts/generate_dataset.py
Step 2 — Run Phase 2 (EDA & Cleaning)
jupyter notebook notebooks/website_analysis.ipynb
Step 3 — Run Phase 3 (Business Analysis)
jupyter notebook notebooks/phase3_analysis.ipynb
Step 4 — Execute all cells
Kernel → Restart & Run All

Folder Structure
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
Resume Value
What this project demonstrates:

✅ End-to-end data pipeline ownership (generation → cleaning → analysis → insight)
✅ Business-context thinking — every chart answers a real commercial question
✅ Python proficiency: Pandas, Matplotlib, Seaborn, NumPy, nbformat
✅ Data cleaning and validation best practices
✅ Correlation analysis and statistical interpretation
✅ Ability to translate data findings into actionable business recommendations
✅ Professional project structuring and documentation
Suitable for roles: Data Analyst · Business Analyst · Marketing Analyst · Product Analyst · Data Science (entry-level)

Project Status
Phase	Description	Status
1	Dataset Creation & Engineering	✅ Complete
2	EDA & Data Cleaning	✅ Complete
3	Advanced Business Analysis	✅ Complete
4	Professional Packaging	✅ Complete
Built with Python · Analysed with Pandas & Seaborn · Documented for portfolio useThis project explores those questions through structured data analysis and clear business recommendations.

---

## Project Objective

The objective was to transform raw traffic data into useful decisions.

This project focuses on:

* Traffic source performance
* Conversion behaviour
* Bounce rate analysis
* Device-wise engagement trends
* Seasonal revenue patterns
* Landing page effectiveness
* Market-level revenue opportunities

---

## Tools Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Jupyter Notebook

---

## Dataset

This project uses a synthetic e-commerce traffic dataset created for learning and portfolio purposes.

The dataset contains 1,000 records across multiple traffic channels, devices, countries, and landing pages.

### Main Columns

* `date` – session date
* `traffic_source` – source of traffic (Google, Email, Referral, etc.)
* `device_type` – mobile, desktop, tablet
* `country` – visitor country
* `landing_page` – page where session started
* `sessions` – visits count
* `page_views` – pages viewed
* `bounce_rate` – single-page exits (%)
* `avg_session_duration` – time spent on site
* `conversions` – completed purchases
* `revenue` – generated revenue

Using simulated data allows the workflow to mirror real analytics tasks without using private company data.

---

## Work Done

The project was completed in clear stages.

### 1. Data Cleaning & Preparation

* Checked missing values
* Reviewed data types
* Converted date columns
* Created month and weekday fields
* Calculated conversion rate
* Validated numerical values

### 2. Exploratory Analysis

* Traffic source breakdown
* Device usage patterns
* Country-wise traffic distribution
* Sessions over time
* User engagement trends

### 3. Business Analysis

* Revenue by traffic source
* Conversion rate by source
* Bounce rate by device type
* Monthly sessions and revenue trend
* Top landing pages by traffic
* Top landing pages by conversions
* Revenue by country
* Sessions by day of week
* Correlation between website metrics

---

## Key Findings

Some of the most useful insights from the project:

* Google was the highest revenue-generating traffic source.
* Referral traffic showed strong conversion efficiency.
* Mobile users had a higher bounce rate than desktop users.
* The homepage attracted strong traffic but showed room for conversion improvement.
* December delivered the highest revenue, showing seasonal demand.
* Lower bounce rates were generally associated with better conversion outcomes.

---

## Recommendations

Based on the analysis:

1. Increase investment in high-performing traffic channels.
2. Improve mobile experience, speed, and checkout usability.
3. Optimise high-traffic landing pages with stronger calls to action.
4. Prepare campaigns ahead of peak seasonal months.
5. Use top-converting pages as templates for weaker pages.

---

## Project Structure

```text id="n9uyq8"
website-traffic-conversion-analytics/
├── data/
├── notebooks/
├── scripts/
├── reports/
└── README.md
```

---

## Why I Built This Project

I wanted to build something beyond a basic charting project.

The focus here was not only on visualisation, but on using data to answer practical business questions and recommend actions.

This project helped strengthen my skills in:

* Data cleaning
* Exploratory analysis
* Business thinking with data
* Presenting findings clearly
* Working with Python notebooks

---

## Future Improvements

Possible next steps for this project:

* Power BI dashboard version
* SQL reporting workflow
* Customer segmentation analysis
* Funnel drop-off tracking
* A/B testing scenarios
* Forecasting future revenue trends

