"""
Task 5: Interactive Business Dashboard in Streamlit
Global Superstore Sales & Profit Dashboard

Run locally with:
    pip install streamlit pandas plotly
    streamlit run app.py
"""
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Global Superstore Dashboard", layout="wide", page_icon="📊")

def apply_custom_css():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600&display=swap');
        
        html, body, [class*="css"] {
            font-family: 'Outfit', sans-serif;
        }
        
        /* Main background */
        .stApp {
            background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
            color: #f8fafc;
        }
        
        /* Hide main menu and footer */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        
        /* Metric cards */
        div[data-testid="stMetricValue"] {
            font-size: 2rem;
            background: -webkit-linear-gradient(45deg, #ff00cc, #3333ff);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 600;
        }
        div[data-testid="metric-container"] {
            background: rgba(255, 255, 255, 0.03);
            border: 1px solid rgba(255, 255, 255, 0.1);
            padding: 1.5rem;
            border-radius: 15px;
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
            backdrop-filter: blur(10px);
            -webkit-backdrop-filter: blur(10px);
            transition: transform 0.3s ease;
        }
        div[data-testid="metric-container"]:hover {
            transform: translateY(-5px);
            border: 1px solid rgba(255, 0, 204, 0.5);
        }
        
        /* Sidebar styling */
        [data-testid="stSidebar"] {
            background-color: rgba(15, 23, 42, 0.9) !important;
            border-right: 1px solid rgba(255,255,255,0.1);
        }
        
        /* Headings */
        h1, h2, h3 {
            background: -webkit-linear-gradient(45deg, #00f2fe, #4facfe);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        </style>
    """, unsafe_allow_html=True)

apply_custom_css()

# ---------------------------------------------------------------
# Load data
# ---------------------------------------------------------------
@st.cache_data
def load_data():
    # Real Global Superstore dataset (1,000 real orders)
    df = pd.read_csv("data/Global_Superstore.csv", encoding="utf-8-sig")
    df.columns = [c.strip() for c in df.columns]
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
    return df

df = load_data()

st.title("📊 Global Superstore — Sales & Profit Dashboard")
st.caption(
    "Interactive BI dashboard for analyzing sales, profit, and segment-wise performance. "
    "Data is the real Global Superstore dataset (1,000 real orders)."
)

# ---------------------------------------------------------------
# Sidebar filters
# ---------------------------------------------------------------
st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Region", options=sorted(df["Region"].unique()), default=sorted(df["Region"].unique())
)
categories = st.sidebar.multiselect(
    "Category", options=sorted(df["Category"].unique()), default=sorted(df["Category"].unique())
)

available_subcats = sorted(df[df["Category"].isin(categories)]["Sub-Category"].unique())
subcats = st.sidebar.multiselect("Sub-Category", options=available_subcats, default=available_subcats)

min_date, max_date = df["Order Date"].min(), df["Order Date"].max()
date_range = st.sidebar.date_input("Order Date Range", value=(min_date, max_date),
                                    min_value=min_date, max_value=max_date)

filtered = df[
    df["Region"].isin(regions)
    & df["Category"].isin(categories)
    & df["Sub-Category"].isin(subcats)
]
if isinstance(date_range, tuple) and len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered = filtered[(filtered["Order Date"] >= start) & (filtered["Order Date"] <= end)]

if filtered.empty:
    st.warning("No data matches the selected filters. Please broaden your selection.")
    st.stop()

# ---------------------------------------------------------------
# KPI row
# ---------------------------------------------------------------
total_sales = filtered["Sales"].sum()
total_profit = filtered["Profit"].sum()
total_orders = filtered["Order ID"].nunique()
profit_margin = (total_profit / total_sales * 100) if total_sales else 0

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Sales", f"${total_sales:,.0f}")
k2.metric("Total Profit", f"${total_profit:,.0f}")
k3.metric("Orders", f"{total_orders:,}")
k4.metric("Profit Margin", f"{profit_margin:.1f}%")

st.divider()

# ---------------------------------------------------------------
# Charts row 1: Sales by Region, Sales & Profit by Category
# ---------------------------------------------------------------
c1, c2 = st.columns(2)

with c1:
    region_summary = filtered.groupby("Region", as_index=False)[["Sales", "Profit"]].sum()
    fig_region = px.bar(region_summary, x="Region", y="Sales", color="Region",
                         title="Total Sales by Region", text_auto=".2s",
                         color_discrete_sequence=px.colors.qualitative.Pastel)
    fig_region.update_layout(template="plotly_dark", plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_region, use_container_width=True)

with c2:
    cat_summary = filtered.groupby("Category", as_index=False)[["Sales", "Profit"]].sum()
    fig_cat = px.bar(cat_summary, x="Category", y=["Sales", "Profit"], barmode="group",
                      title="Sales vs Profit by Category",
                      color_discrete_sequence=["#00f2fe", "#ff00cc"])
    fig_cat.update_layout(template="plotly_dark", plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_cat, use_container_width=True)

# ---------------------------------------------------------------
# Charts row 2: Sub-category profit, Sales trend over time
# ---------------------------------------------------------------
c3, c4 = st.columns(2)

with c3:
    subcat_summary = filtered.groupby("Sub-Category", as_index=False)["Profit"].sum().sort_values("Profit")
    fig_subcat = px.bar(subcat_summary, x="Profit", y="Sub-Category", orientation="h",
                         title="Profit by Sub-Category", color="Profit",
                         color_continuous_scale="agsunset")
    fig_subcat.update_layout(template="plotly_dark", plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_subcat, use_container_width=True)

with c4:
    trend = filtered.set_index("Order Date").resample("ME")[["Sales", "Profit"]].sum().reset_index()
    fig_trend = px.line(trend, x="Order Date", y=["Sales", "Profit"], title="Monthly Sales & Profit Trend",
                        color_discrete_sequence=["#00f2fe", "#ff00cc"])
    fig_trend.update_layout(template="plotly_dark", plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_trend, use_container_width=True)

st.divider()

# ---------------------------------------------------------------
# Top 5 customers by sales
# ---------------------------------------------------------------
st.subheader("🏆 Top 5 Customers by Sales")
top_customers = (
    filtered.groupby("Customer Name", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
    .head(5)
)
fig_top = px.bar(top_customers, x="Sales", y="Customer Name", orientation="h",
                  title="Top 5 Customers by Sales", color="Sales", color_continuous_scale="Purpor")
fig_top.update_layout(yaxis={"categoryorder": "total ascending"}, template="plotly_dark", plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
st.plotly_chart(fig_top, use_container_width=True)

with st.expander("View filtered raw data"):
    st.dataframe(filtered.sort_values("Order Date", ascending=False), use_container_width=True)

st.caption("Built with Streamlit + Plotly — Task 5, DevelopersHub Data Science Advanced Internship")
