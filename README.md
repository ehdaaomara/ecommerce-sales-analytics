# E-Commerce Sales Analytics

**End-to-end sales performance analysis** — from raw order data to business recommendations.

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![SQL](https://img.shields.io/badge/SQL-15%2B%20Queries-CC2927?logo=postgresql&logoColor=white)](sql/analysis_queries.sql)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)

---

## Business Problem

An e-commerce company needs to understand **what drives revenue**, **where growth comes from**, and **where money is being lost** — so leadership can plan inventory, marketing, and customer strategy for 2025.

**Objective:** Analyze 2 years of order data, identify patterns, and deliver **data-backed recommendations** stakeholders can act on.

---

## Executive Summary

| KPI | Value |
|-----|------:|
| Total Revenue (Completed Orders) | **$235,478** |
| Total Orders Analyzed | 5,000 |
| Completed Orders | 3,293 |
| Average Order Value (AOV) | **$71.51** |
| Unique Customers | 790 |
| Date Range | Jan 2023 – Dec 2024 |
| Overall Return Rate | 16.8% |

---

## Key Findings

### 1. Seasonality — Q4 matters
- **26.4%** of annual revenue is generated in **Q4** (Oct–Dec).
- Sales show a clear holiday-season uplift; inventory and campaigns should be planned ahead of October.

### 2. Product performance — Electronics leads
| Category | Revenue | Share |
|----------|--------:|------:|
| Electronics | $73,472 | 31.2% |
| Home & Kitchen | $47,098 | 20.0% |
| Clothing | $41,937 | 17.8% |
| Sports | $38,966 | 16.6% |
| Beauty | $34,005 | 14.4% |

**Top product:** Smart Watch ($37,002 revenue)

### 3. Customer segments — Consumers drive volume
| Segment | Revenue | Orders | AOV |
|---------|--------:|-------:|----:|
| Consumer | $141,319 | 1,948 | $72.55 |
| Corporate | $58,798 | 841 | $69.91 |
| Home Office | $35,362 | 504 | $70.16 |

Consumers generate **60% of revenue** and the highest AOV — they are the core growth segment.

### 4. Geographic concentration — Egypt is the top market
| Country | Revenue |
|---------|--------:|
| Egypt | $70,213 |
| UK | $28,320 |
| Saudi Arabia | $27,267 |
| Morocco | $25,175 |
| Jordan | $24,446 |

Egypt accounts for ~**30%** of total revenue; international expansion should build on proven demand in MENA and Europe.

### 5. Discounts — deeper discounts do not increase order value
| Discount Tier | Avg Order Value |
|---------------|----------------:|
| No discount | $74.08 |
| 1–10% | $72.14 |
| 10%+ | $66.80 |

Heavy discounting **reduces** average order value. Promotions should be targeted, not blanket.

### 6. Returns — revenue leakage risk
- **16.8%** of all orders are returned.
- Electronics has the highest return rate (**17.3%**) — the top revenue category is also the highest-risk for margin loss.

---

## Business Recommendations

| Priority | Recommendation | Rationale | Expected Impact |
|:--------:|----------------|-----------|-----------------|
| **High** | Launch Q4 pre-holiday campaign starting **September** | Q4 drives 26%+ of revenue; early campaigns capture demand before peak season | +15–20% Q4 revenue |
| **High** | Build a **Consumer loyalty program** (repeat purchase incentives) | Consumers = 60% of revenue and highest AOV; retention is cheaper than acquisition | Higher repeat rate & LTV |
| **High** | Increase **Electronics** stock before Q4 | Top category by revenue; highest demand in holiday period | Fewer stockouts, more revenue |
| **Medium** | Reduce returns in **Electronics** (quality checks, better product descriptions) | Highest revenue category + highest return rate (17.3%) | Protect margin, reduce leakage |
| **Medium** | Shift discount strategy from **10%+ blanket discounts** to targeted 1–10% offers | Deep discounts lower AOV ($66.80 vs $74.08 without discount) | Improve profitability per order |
| **Medium** | Localize marketing for **Egypt, UK, and Saudi Arabia** | Top 3 countries = 50%+ of revenue | Better ROI on ad spend |
| **Low** | Promote **Credit Card** and **Debit Card** checkout (80% of completed orders) | Dominant payment methods; optimize checkout flow around them | Higher conversion rate |

---

## Methodology

```
Raw Data (CSV) → Data Quality Check → Data Cleaning → EDA → Visualization → Insights → Recommendations
```

**Data cleaning steps applied:**
1. Identified missing values in `city` (~2%) and `discount` (~2%)
2. Imputed missing `city` using the mode per country
3. Filled missing `discount` with `0` (no discount applied)
4. Filtered to **Completed** orders for revenue analysis
5. Excluded **Returned** and **Cancelled** orders from revenue KPIs

**Analysis dimensions:**
- Time series (monthly revenue & order volume)
- Product & category performance
- Customer segment behavior
- Geographic breakdown
- Payment method distribution
- Discount impact on order value

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| **Python** | Primary analysis language |
| **Pandas** | Data manipulation & aggregation |
| **NumPy** | Numerical operations |
| **Matplotlib & Seaborn** | Charts and visualizations |
| **Jupyter Notebook** | Interactive analysis & documentation |
| **SQL** | Equivalent queries for database-style analysis |
| **Git** | Version control |

---

## Project Structure

```
ecommerce-sales-analytics/
├── data/
│   └── sales_data.csv              # 5,000 order records
├── notebooks/
│   └── 01_sales_analysis.ipynb     # Full analysis (run this)
├── sql/
│   └── analysis_queries.sql        # 15+ SQL queries
├── scripts/
│   └── generate_sample_data.py     # Dataset generator
├── reports/                        # Charts (generated after running notebook)
├── requirements.txt
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation & run

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/ecommerce-sales-analytics.git
cd ecommerce-sales-analytics

# Create virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate   # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Generate data (optional — CSV is included)
python scripts/generate_sample_data.py

# Run the analysis
jupyter notebook notebooks/01_sales_analysis.ipynb
```

In the notebook: **Cell → Run All** to reproduce the full analysis and save charts to `reports/`.

---

## Visualizations

Charts are generated when you run the notebook:

| Chart | Description |
|-------|-------------|
| `monthly_trends.png` | Monthly revenue and order volume (2023–2024) |
| `category_performance.png` | Revenue share and ranking by product category |
| `customer_segments.png` | Average order value by customer segment |
| `geographic_analysis.png` | Revenue by country |
| `payment_discount.png` | Payment methods and discount tier impact |

> **Tip for GitHub:** After running the notebook, commit the `reports/` images so recruiters see charts directly on your repo without running code.

---

## SQL Analysis

The file [`sql/analysis_queries.sql`](sql/analysis_queries.sql) contains **15+ SQL queries** covering the same business questions as the Python notebook:

- Data exploration & missing value checks
- Revenue by order status and month
- Top products and categories
- Customer lifetime value
- Geographic and payment analysis
- Discount impact

**Why SQL is included:** In production, data lives in a database (PostgreSQL, MySQL, etc.). Analysts extract data with SQL first, then analyze in Python. This project demonstrates both skills.

**To run SQL locally:** Import `data/sales_data.csv` into [DB Browser for SQLite](https://sqlitebrowser.org/) as table `sales_data`, then execute queries from the SQL file.

---

## Dataset Schema

| Column | Type | Description |
|--------|------|-------------|
| `order_id` | string | Unique order identifier |
| `order_date` | date | Order date |
| `customer_id` | string | Customer identifier |
| `customer_name` | string | Customer full name |
| `city` | string | Customer city |
| `country` | string | Customer country |
| `customer_segment` | string | Consumer / Corporate / Home Office |
| `product_category` | string | Product category |
| `product_name` | string | Product name |
| `quantity` | int | Units ordered |
| `unit_price` | float | Price per unit (USD) |
| `discount` | float | Discount rate (0.15 = 15%) |
| `total_amount` | float | Final order amount (USD) |
| `payment_method` | string | Payment type |
| `order_status` | string | Completed / Returned / Cancelled |

---

## What This Project Demonstrates (for recruiters)

- Translating a **business question** into an analytical plan
- **Data cleaning** with documented decisions
- **Exploratory data analysis** across multiple dimensions
- Building **clear visualizations** for non-technical stakeholders
- Writing **actionable recommendations** tied to data evidence
- Proficiency in **Python and SQL**
- Professional **project structure** suitable for portfolio review

