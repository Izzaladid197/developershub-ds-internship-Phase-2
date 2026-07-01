# Task 5 — Interactive Business Dashboard in Streamlit (Global Superstore)

## Objective
Build an interactive dashboard to analyse **sales, profit and segment-wise performance**,
with filters and key performance indicators.

## Dataset
**Global Superstore** — 51,290 orders across 147 countries, with Sales, Profit, Quantity,
Discount, Region, Category, Sub-Category, Segment and Customer fields. Loaded directly from
a public GitHub mirror inside the app.

## Deliverables
- **`app.py`** — the interactive Streamlit dashboard (the main deliverable).
- **`superstore_eda.ipynb`** — a companion notebook with the data cleaning and EDA that
  back the dashboard (problem statement → cleaning → EDA → insights).

## Dashboard features
- **Filters** (sidebar): Region, Category, Sub-Category, and an order-date range. Filters cascade.
- **KPIs**: Total Sales, Total Profit, Profit Margin, and number of Orders.
- **Charts**: Sales & Profit trend over time, Sales by Category, Sales by Region, Profit by
  Sub-Category (loss-making ones highlighted), and **Top 5 Customers by Sales**.
- A filtered-data table for drill-down.

## How to run
```bash
pip install -r ../requirements.txt
streamlit run app.py
```
The app opens in your browser at `http://localhost:8501`.

## Key Findings
- ~**$12.6M** total sales at roughly an **11–12%** profit margin.
- **Technology** is the strongest category; some sub-categories (e.g. Tables) are
  loss-making and need pricing/discount review.
- **High discounts correlate with negative profit** — a key lever for management.
- A small set of top customers drives a large share of sales and should be prioritised.
