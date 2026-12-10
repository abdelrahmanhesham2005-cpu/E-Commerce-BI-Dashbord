from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="E-commerce Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv(Path(__file__).parent / "data" / "ecommerce_sales_34500.csv", parse_dates=["order_date"])
    df["month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()
    return df

df = load_data()

st.sidebar.title("Filters")
cats = st.sidebar.multiselect("Category", sorted(df["category"].unique()), default=sorted(df["category"].unique()))
regions = st.sidebar.multiselect("Region", sorted(df["region"].unique()), default=sorted(df["region"].unique()))
pays = st.sidebar.multiselect("Payment method", sorted(df["payment_method"].unique()), default=sorted(df["payment_method"].unique()))

data = df[df["category"].isin(cats) & df["region"].isin(regions) & df["payment_method"].isin(pays)]

if data.empty:
    st.warning("No data for these filters. Please select something.")
    st.stop()

revenue = data["total_amount"].sum()
profit = data["profit_margin"].sum()
margin = profit / revenue * 100
return_rate = (data["returned"] == "Yes").mean() * 100

st.title("E-commerce BI Dashboard")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Revenue", f"{revenue/1e6:.2f}M")
c2.metric("Profit", f"{profit/1e6:.2f}M")
c3.metric("Margin", f"{margin:.1f}%", f"{margin - 15:+.1f} pts vs target 15%")
c4.metric("Return Rate", f"{return_rate:.1f}%", f"{return_rate - 6:+.1f} pts vs target 6%", delta_color="inverse")

by_cat = data.groupby("category")[["total_amount", "profit_margin"]].sum()
by_cat["margin"] = by_cat["profit_margin"] / by_cat["total_amount"] * 100
worst = by_cat["margin"].idxmin()
if by_cat["margin"].min() < 15:
    st.warning(f"⚠️ {worst} has the lowest margin: {by_cat['margin'].min():.1f}% (target 15%)")
else:
    st.success("✅ All categories meet the margin target")

monthly = data.groupby("month", as_index=False)["total_amount"].sum()
st.plotly_chart(px.line(monthly, x="month", y="total_amount", title="Monthly Revenue (Trend)"), use_container_width=True)

left, right = st.columns(2)
left.plotly_chart(px.bar(by_cat.reset_index(), x="category", y="total_amount", color="margin",
                         title="Revenue by Category (color = margin %)"), use_container_width=True)
right.plotly_chart(px.box(data, x="region", y="delivery_time_days", title="Delivery Time by Region"),
                   use_container_width=True)

st.download_button("Download filtered CSV", data.to_csv(index=False).encode("utf-8"), "filtered_data.csv", "text/csv")
