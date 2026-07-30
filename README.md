# Sales Performance Analysis — Identifying Regional Revenue Decline

## 📌 Problem Statement
The company wants to understand overall sales performance across regions, product categories, and customer segments for 2024-2025, and identify why the South region underperformed in Q3 2025.

## 🛠️ Tools & Skills Used
- Python (pandas, matplotlib, seaborn)
- Data cleaning & aggregation
- Exploratory Data Analysis (EDA)
- Business insight generation

## 📂 Dataset
- **Source:** Simulated retail sales dataset (5,000 transactions, 2024–2025)
- **Size:** 5,000 rows, 9 columns
- **Columns:** OrderID, OrderDate, Region, Category, Segment, Quantity, UnitPrice, Sales, Profit
- **Description:** Order-level transaction data across 4 regions (North, South, East, West), 5 product categories, and 3 customer segments (Consumer, Corporate, Small Business)

## 🔍 Approach
1. **Data Cleaning** — Parsed order dates, derived Year/Quarter/Month fields for time-based analysis
2. **Exploratory Analysis** — Calculated overall KPIs (total sales, profit, average order value, profit margin)
3. **Deep Dive Analysis** — Broke down sales by region, category, and customer segment; tracked quarterly trends per region to isolate the underperforming period
4. **Visualization** — Built 5 charts covering trend, regional comparison, category performance, and segment mix

## 📊 Dashboard / Visuals

**Quarterly Sales Trend**
![quarterly trend](images/01_quarterly_sales_trend.png)

**Sales by Region**
![region sales](images/02_sales_by_region.png)

**Regional Trend by Quarter (shows the South Q3 2025 dip)**
![regional trend](images/03_regional_trend.png)

**Sales by Category**
![category sales](images/04_sales_by_category.png)

**Customer Segment Mix**
![segment mix](images/05_segment_mix.png)

## 💡 Key Insights
- Total sales across the period were ₹31.9L with an overall profit margin of 32.4%, consistent across categories
- **South region underperformed all other regions**, generating ₹4.96L in total sales vs ₹9.91L for the top-performing East region
- South region sales **dropped 24.1% quarter-over-quarter** from Q2 2025 (₹59K) to Q3 2025 (₹45K), while other regions held steady — this is the clearest anomaly in the dataset
- **Furniture and Electronics** are the top two revenue-driving categories, together contributing over 75% of total sales
- All product categories maintain a similar profit margin (~32%), meaning the revenue gap is driven by volume/regional issues, not pricing or cost structure

## ✅ Recommendations
- Investigate South region's Q3 2025 drop specifically — check for stockouts, sales team changes, competitor activity, or reduced marketing spend in that quarter
- Reallocate marketing/promotional budget toward South region to close the gap with East and North
- Since Furniture and Electronics drive most revenue, prioritize inventory planning and upsell campaigns around these categories
- Given consistent margins across categories, focus growth efforts on volume and regional reach rather than pricing changes

## 📁 Repository Structure
```
sales-performance-analysis/
├── data/
│   ├── sales_data.csv
│   └── summary_stats.txt
├── images/
│   ├── 01_quarterly_sales_trend.png
│   ├── 02_sales_by_region.png
│   ├── 03_regional_trend.png
│   ├── 04_sales_by_category.png
│   └── 05_segment_mix.png
├── analysis.py
├── generate_data.py
└── README.md
```

## 🔗 Links
- LinkedIn/Portfolio: [(https://www.linkedin.com/in/afra-shaik-952905328)]
