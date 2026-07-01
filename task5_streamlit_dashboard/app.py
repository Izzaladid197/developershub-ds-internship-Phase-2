"""
Task 5 — Interactive Business Dashboard (Global Superstore)
DevelopersHub Corporation — Data Science & Analytics Advanced Internship

Run with:
    streamlit run app.py
"""
import pandas as pd
import plotly.express as px
import streamlit as st

DATA_URL = ("https://raw.githubusercontent.com/anurag3290/"
            "Retail-Giant-Sales-Forecasting-Time-Series-Modelling/master/"
            "Global%20Superstore.csv")

st.set_page_config(page_title="Global Superstore Dashboard",
                   page_icon="📊", layout="wide")


@st.cache_data
def load_data():
    df = pd.read_csv(DATA_URL, encoding="latin-1")
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce", dayfirst=True)
    for col in ["Sales", "Profit", "Quantity", "Discount", "Shipping Cost"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Order Date", "Sales", "Profit"])
    df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    return df


df = load_data()

st.title("📊 Global Superstore — Business Intelligence Dashboard")
st.caption("Interactive analysis of sales, profit and segment performance.")

# ---------------- Sidebar filters ----------------
st.sidebar.header("Filters")
regions = sorted(df["Region"].dropna().unique())
sel_region = st.sidebar.multiselect("Region", regions, default=regions)

cats = sorted(df.loc[df["Region"].isin(sel_region), "Category"].dropna().unique())
sel_cat = st.sidebar.multiselect("Category", cats, default=cats)

subs = sorted(df.loc[df["Region"].isin(sel_region) & df["Category"].isin(sel_cat),
                     "Sub-Category"].dropna().unique())
sel_sub = st.sidebar.multiselect("Sub-Category", subs, default=subs)

min_d, max_d = df["Order Date"].min(), df["Order Date"].max()
sel_dates = st.sidebar.date_input("Order date range", value=(min_d, max_d),
                                  min_value=min_d, max_value=max_d)

mask = (df["Region"].isin(sel_region) & df["Category"].isin(sel_cat)
        & df["Sub-Category"].isin(sel_sub))
if isinstance(sel_dates, (list, tuple)) and len(sel_dates) == 2:
    start, end = pd.to_datetime(sel_dates[0]), pd.to_datetime(sel_dates[1])
    mask &= df["Order Date"].between(start, end)
fdf = df[mask]

if fdf.empty:
    st.warning("No data for the selected filters. Try widening them.")
    st.stop()

# ---------------- KPI row ----------------
total_sales = fdf["Sales"].sum()
total_profit = fdf["Profit"].sum()
margin = (total_profit / total_sales * 100) if total_sales else 0
orders = fdf["Order ID"].nunique() if "Order ID" in fdf.columns else len(fdf)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"${total_sales:,.0f}")
c2.metric("Total Profit", f"${total_profit:,.0f}")
c3.metric("Profit Margin", f"{margin:.1f}%")
c4.metric("Orders", f"{orders:,}")

st.divider()

# ---------------- Trend + category ----------------
left, right = st.columns((2, 1))
with left:
    st.subheader("Sales & Profit over time")
    trend = fdf.groupby("Month")[["Sales", "Profit"]].sum().reset_index()
    fig = px.line(trend, x="Month", y=["Sales", "Profit"], markers=True)
    fig.update_layout(legend_title_text="", margin=dict(t=10))
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Sales by Category")
    cat_sales = fdf.groupby("Category")["Sales"].sum().sort_values().reset_index()
    fig = px.bar(cat_sales, x="Sales", y="Category", orientation="h", color="Category")
    fig.update_layout(showlegend=False, margin=dict(t=10))
    st.plotly_chart(fig, use_container_width=True)

# ---------------- Region + Sub-Category ----------------
left, right = st.columns(2)
with left:
    st.subheader("Sales by Region")
    reg = fdf.groupby("Region")["Sales"].sum().sort_values(ascending=False).reset_index()
    st.plotly_chart(px.bar(reg, x="Region", y="Sales", color="Region")
                    .update_layout(showlegend=False, margin=dict(t=10)),
                    use_container_width=True)
with right:
    st.subheader("Profit by Sub-Category")
    sub = (fdf.groupby("Sub-Category")["Profit"].sum()
              .sort_values().reset_index())
    fig = px.bar(sub, x="Profit", y="Sub-Category", orientation="h",
                 color=sub["Profit"] > 0,
                 color_discrete_map={True: "#2e8b57", False: "#c0392b"})
    fig.update_layout(showlegend=False, margin=dict(t=10))
    st.plotly_chart(fig, use_container_width=True)

# ---------------- Top 5 customers ----------------
st.subheader("Top 5 Customers by Sales")
top5 = (fdf.groupby("Customer Name")["Sales"].sum()
           .sort_values(ascending=False).head(5).reset_index())
c1, c2 = st.columns((1, 1))
with c1:
    st.dataframe(top5.style.format({"Sales": "${:,.0f}"}), use_container_width=True)
with c2:
    st.plotly_chart(px.bar(top5, x="Sales", y="Customer Name", orientation="h",
                           color="Customer Name")
                    .update_layout(showlegend=False, margin=dict(t=10)),
                    use_container_width=True)

with st.expander("Show filtered data"):
    st.dataframe(fdf.head(500), use_container_width=True)

st.caption("Data: Global Superstore dataset · Built with Streamlit & Plotly")
