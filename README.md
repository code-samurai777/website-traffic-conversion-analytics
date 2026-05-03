# 📊 E-Commerce Traffic Intelligence: End-to-End Web Analytics Pipeline

Python · Pandas · Jupyter

---

## Overview

A complete, end-to-end data analytics project that simulates a real-world e-commerce web analytics workflow. The project covers data engineering, exploratory analysis, and business-focused visualisation to answer a key question:

**Where should a business invest to grow revenue?**

The dataset models:

* 1,000 sessions
* 12 months
* 12 traffic sources
* 17 countries
* 17 landing pages

It is structured to reflect realistic distributions seen in tools like Google Analytics.

---

## Business Problem

A mid-size e-commerce company is investing across multiple digital channels but lacks clarity on performance.

They are unable to determine:

* Which channels drive the most revenue
* Why mobile conversion rates are low
* Which landing pages perform best
* When to prioritise marketing spend

---

## Key Questions Answered

* Which traffic channels generate the highest revenue and conversion rates?
* Which device type has the worst engagement?
* Which landing pages convert best — and which ones waste traffic?
* When should the company concentrate ad spend?
* What actions should be prioritised to improve performance?

---

## Dataset Features

| Column               | Type        | Description                                    |
| -------------------- | ----------- | ---------------------------------------------- |
| date                 | Date        | Session date (Jan–Dec 2025)                    |
| traffic_source       | Categorical | Origin channel (Google, Facebook, Email, etc.) |
| medium               | Categorical | Marketing medium (CPC, organic, social, email) |
| device_type          | Categorical | Mobile / Desktop / Tablet                      |
| country              | Categorical | 17 countries (US-weighted)                     |
| landing_page         | Categorical | Entry page                                     |
| sessions             | Integer     | Number of visits                               |
| page_views           | Integer     | Pages viewed                                   |
| bounce_rate          | Float       | % single-page sessions                         |
| avg_session_duration | Float       | Time on site (seconds)                         |
| conversions          | Integer     | Completed purchases                            |
| revenue              | Float       | Revenue in USD                                 |

**Dataset Summary:**

* 97,959 total sessions
* $507,518 total revenue
* 4.05% overall conversion rate 

---

## Tools & Technologies

* Python 3.10+
* Pandas, NumPy
* Matplotlib, Seaborn
* Jupyter Notebook
* nbformat (for notebook generation)

---

## Analysis Performed

### Data Cleaning & Preparation

* Checked data types and missing values
* Removed duplicates
* Standardised text data
* Validated numerical ranges
* Converted date fields and created time-based features
* Generated descriptive statistics

---

### Business Analysis

| Analysis                         | Business Question               |
| -------------------------------- | ------------------------------- |
| Revenue by Traffic Source        | Where does money come from?     |
| Conversion Rate by Source        | Which channel sends buyers?     |
| Bounce Rate by Device            | Where are we losing users?      |
| Monthly Sessions & Revenue       | When should we spend more?      |
| Top Landing Pages by Sessions    | Where do users enter?           |
| Top Landing Pages by Conversions | What actually sells?            |
| Revenue by Country               | Which markets perform best?     |
| Sessions by Day of Week          | When are users active?          |
| Correlation Heatmap              | How do metrics relate?          |
| Bounce vs Conversions            | Does engagement impact revenue? |

---

## Major Insights

* Google drives the highest revenue across channels.
* Mobile bounce rate is higher than desktop, affecting conversions.
* Checkout and cart pages convert far better than informational pages.
* High traffic does not always translate into high revenue — conversion quality matters.
* Bounce rate and conversions show a negative correlation.

---

## Business Recommendations

| Priority  | Recommendation                                 | Impact                    |
| --------- | ---------------------------------------------- | ------------------------- |
| 🔴 High   | Increase investment in top-performing channels | Direct revenue growth     |
| 🔴 High   | Improve mobile UX and checkout experience      | Recover lost conversions  |
| 🟡 Medium | Focus traffic on high-converting pages         | Better ROI                |
| 🟡 Medium | Launch campaigns before peak months            | Lower costs, better reach |
| 🟢 Low    | Improve low-conversion pages with better UX    | Incremental improvement   |

---

Built with Python · Analysed with Pandas & Seaborn · Structured for portfolio use
