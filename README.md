# E-Commerce Conversion Funnel & Cart Abandonment Analysis

An end-to-end data analytics project analyzing **1.1M+ e-commerce clickstream events** to uncover user journey bottlenecks, cart abandonment patterns, and brand-level conversion performance.

## 📊 Dashboard Preview
[View Live Interactive Tableau Dashboard](https://public.tableau.com/views/ecommerce_funnel_dashboard/E-CommerceConversionFunnelDrop-offAnalysis?:language=en-US&:display_count=n&:origin=viz_share_link)

![E-Commerce Conversion Funnel & Drop-off Analysis](dashboard_preview.png)
---

## 🔍 Key Business Insights
* **Overall Funnel Conversion:** Out of **220,482 total sessions**, **207,044** included product views, **50,100** reached cart addition (**24.2% view-to-cart rate**), and **8,468** resulted in completed purchases (**3.84% overall session conversion**).
* **Cart Abandonment Bottleneck:** **83.1%** of sessions with cart activity ended without a purchase, peaking at **87.7%** on November 5 before dipping to **84.7%** on November 8.
* **User Journey Transitions (Window Functions):** Sequential path analysis revealed that **65.3%** of `cart` actions were immediately followed by another `cart` addition (multi-item browsing), while only **1.06%** transitioned directly to a `purchase` event.
* **Brand Efficiency vs. Revenue:** **irisk** (23.76%) and **runail** (22.42%) achieved the highest purchase conversion rates, whereas **strong** generated **$11,140** in revenue despite a **2.22%** conversion rate—highlighting an opportunity for checkout optimization.

---

## 🛠️ Tech Stack & Architecture
1. **Python (`pandas`, `SQLAlchemy`, `pymysql`):** Automated ETL ingestion of 1.1M+ raw clickstream records into MySQL with data cleaning and batch loading.
2. **MySQL (CTEs, Indexing, `LEAD` Window Functions):** Session-level funnel aggregation, daily abandonment rate tracking, brand conversion metrics, and next-step event transition modeling.
3. **Tableau Public:** Interactive executive dashboard featuring a conversion funnel, daily abandonment trendline, and top brand conversion/revenue comparison.

---

## 📂 Project Structure
```text
ecommerce-funnel-analysis/
├── sql/                        # MySQL schema, sessionization & window function queries
├── src/
│   ├── inspect_data.py         # Initial exploratory data profiling
│   └── etl_pipeline.py         # Python-to-MySQL batch ETL script
├── ecommerce_funnel_dashboard.twbx  # Packaged Tableau workbook
├── .gitignore
└── README.md