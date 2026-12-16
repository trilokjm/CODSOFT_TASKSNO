
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 SALES ANALYTICS DASHBOARD")
st.markdown("### Interactive Business Intelligence Dashboard")
st.caption("Data Visualization Project | Task 3")

# --------------------------------
# LOAD DATASET
# --------------------------------

DATA_PATH = Path(__file__).parent / "sales_data.csv"

df = pd.read_csv(DATA_PATH)

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------

st.sidebar.title("Dashboard Filters")

categories = ["All"] + sorted(df["Category"].dropna().unique().tolist())
cities = ["All"] + sorted(df["City"].dropna().unique().tolist())
products = ["All"] + sorted(df["Product"].dropna().unique().tolist())

selected_category = st.sidebar.selectbox(
    "Select Category", categories
)

selected_city = st.sidebar.selectbox(
    "Select City", cities
)

selected_product = st.sidebar.selectbox(
    "Select Product", products
)

filtered_df = df.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

if selected_city != "All":
    filtered_df = filtered_df[
        filtered_df["City"] == selected_city
    ]

if selected_product != "All":
    filtered_df = filtered_df[
        filtered_df["Product"] == selected_product
    ]

# --------------------------------
# KPI METRICS
# --------------------------------

st.subheader("📌 Business Performance")

total_sales = filtered_df["Sales"].sum()
total_orders = filtered_df["Order_ID"].nunique()
total_quantity = filtered_df["Quantity"].sum()
average_sales = filtered_df["Sales"].mean() if len(filtered_df) else 0

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹{total_sales:,.0f}")
col2.metric("Total Orders", f"{total_orders}")
col3.metric("Units Sold", f"{total_quantity}")
col4.metric("Average Sales", f"₹{average_sales:,.0f}")

st.divider()

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# --------------------------------
# CHART 1: PRODUCT-WISE BAR CHART
# --------------------------------

st.subheader("1. Product-wise Sales")

product_sales = (
    filtered_df.groupby("Product", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)

fig1 = px.bar(
    product_sales,
    x="Product",
    y="Sales",
    color="Product",
    title="Total Revenue by Product",
    text_auto=True,
    template="plotly_white"
)

fig1.update_layout(
    xaxis_title="Product",
    yaxis_title="Revenue (₹)",
    showlegend=False
)

st.plotly_chart(fig1, use_container_width=True)

# --------------------------------
# CHART 2: ORDER-WISE LINE CHART
# --------------------------------

st.subheader("2. Order-wise Sales Analysis")

order_sales = filtered_df.sort_values("Order_ID")

fig2 = px.line(
    order_sales,
    x="Order_ID",
    y="Sales",
    markers=True,
    title="Sales by Order ID",
    template="plotly_white"
)

fig2.update_layout(
    xaxis_title="Order ID",
    yaxis_title="Sales (₹)"
)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------
# CHART 3: CATEGORY PIE CHART
# --------------------------------

st.subheader("3. Category-wise Revenue Distribution")

category_sales = (
    filtered_df.groupby("Category", as_index=False)["Sales"]
    .sum()
)

fig3 = px.pie(
    category_sales,
    names="Category",
    values="Sales",
    hole=0.4,
    title="Revenue Share by Category",
    template="plotly_white"
)

fig3.update_traces(textinfo="percent+label")

st.plotly_chart(fig3, use_container_width=True)

# --------------------------------
# CHART 4: SALES HISTOGRAM
# --------------------------------

st.subheader("4. Sales Distribution")

fig4 = px.histogram(
    filtered_df,
    x="Sales",
    nbins=8,
    title="Distribution of Sales Values",
    color_discrete_sequence=["#3498DB"],
    template="plotly_white"
)

fig4.update_layout(
    xaxis_title="Sales (₹)",
    yaxis_title="Number of Orders"
)

st.plotly_chart(fig4, use_container_width=True)

# --------------------------------
# CHART 5: SCATTER PLOT
# --------------------------------

st.subheader("5. Quantity vs Sales")

fig5 = px.scatter(
    filtered_df,
    x="Quantity",
    y="Sales",
    color="Category",
    size="Unit_Price",
    hover_data=["Product", "City", "Order_ID"],
    title="Relationship Between Quantity and Revenue",
    template="plotly_white"
)

st.plotly_chart(fig5, use_container_width=True)

# --------------------------------
# CITY-WISE SALES
# --------------------------------

st.subheader("6. City-wise Sales Performance")

city_sales = (
    filtered_df.groupby("City", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)

fig6 = px.bar(
    city_sales,
    x="City",
    y="Sales",
    color="Sales",
    title="Revenue by City",
    template="plotly_white"
)

st.plotly_chart(fig6, use_container_width=True)

# --------------------------------
# BUSINESS INSIGHTS
# --------------------------------

st.divider()
st.subheader("💡 Business Insights")

best_product = (
    filtered_df.groupby("Product")["Sales"].sum().idxmax()
)

best_city = (
    filtered_df.groupby("City")["Sales"].sum().idxmax()
)

best_category = (
    filtered_df.groupby("Category")["Sales"].sum().idxmax()
)

col1, col2, col3 = st.columns(3)

col1.success(f"🏆 Best Product\n\n{best_product}")
col2.info(f"🌆 Best City\n\n{best_city}")
col3.warning(f"📦 Best Category\n\n{best_category}")

st.write(
    f"Total revenue generated from the selected records is "
    f"₹{total_sales:,.2f}."
)

# --------------------------------
# DATA TABLE
# --------------------------------

st.divider()
st.subheader("📋 Sales Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# --------------------------------
# DOWNLOAD FILTERED DATA
# --------------------------------

csv_data = filtered_df.to_csv(index=False)

st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=csv_data,
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)

st.caption("Developed by Trilok J.M. | Data Analytics Internship – Task 3")
