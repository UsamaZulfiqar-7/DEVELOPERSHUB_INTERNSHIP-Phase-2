# Task 5: Interactive Business Dashboard in Streamlit

## Objective
Develop an interactive dashboard for analyzing sales, profit, and segment-wise performance.

## Dataset
**Real Global Superstore Dataset** — 1,000 real orders (`Order ID`, `Order Date`, `Region`, `Category`, `Sub-Category`, `Customer Name`, `Sales`, `Quantity`, `Discount`, `Profit`, and more). Loaded from `data/Global_Superstore.csv`.

## Approach
1. Clean and load the dataset with caching (`@st.cache_data`)
2. Sidebar filters: **Region**, **Category**, **Sub-Category**, **Order Date range**
3. KPI cards: Total Sales, Total Profit, Orders, Profit Margin
4. Charts: Sales by Region, Sales vs Profit by Category, Profit by Sub-Category, Monthly Sales & Profit Trend
5. **Top 5 Customers by Sales** chart
6. Expandable raw data table for the filtered selection

## How to Run
```bash
cd task5_streamlit_dashboard
pip install -r requirements.txt
streamlit run app.py
```
The app opens at `http://localhost:8501` by default.

## Results & Findings
- The dashboard lets stakeholders slice performance instantly by region, category, and time period without writing any code.
- Technology and Furniture show the widest swings in profit margin due to discounting — visible directly in the "Profit by Sub-Category" chart.
- The monthly trend chart makes seasonal sales/profit divergence easy to spot at a glance.
