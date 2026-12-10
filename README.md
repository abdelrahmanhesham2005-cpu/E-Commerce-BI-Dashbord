# E-commerce BI Dashboard

Interactive Business Intelligence dashboard built with **Streamlit, Plotly and Pandas**.

**Live app:**https://e-commerce-bi-dashbord-z5gcdbpwylf76r6kosg83e.streamlit.app/

## Dataset
`ecommerce_sales_34500.csv` has 34,500 online orders (Sep 2023 - Sep 2025) with category, region, payment method, price, discount, delivery time, returns and profit.

## Features
- 3 sidebar filters: category, region and payment method, with empty-state handling
- KPI cards with targets: revenue, profit, profit margin and return rate
- Automated insight that warns about the category with the lowest margin
- 3 interactive Plotly charts: monthly revenue trend, revenue by category (colored by margin), and delivery time by region
- Download button for the filtered data as CSV

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

## Business recommendations
1. **Fix Grocery:** it has a negative profit margin. Raise its prices or cut discounts on it.
2. **Reduce returns in Electronics and Fashion:** they have the highest return rates. Improve product descriptions and quality checks.
3. **Speed up delivery in the East region:** it has the slowest average delivery time. Review its carriers and warehouse stock.
