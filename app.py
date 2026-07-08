import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------
# PAGE SETTINGS
# ---------------------------------
st.set_page_config(
    page_title="Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------------------------
# LOAD DATA
# ---------------------------------
df = pd.read_excel("sample_sales_dataset.xlsx")

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Month"] = df["Order Date"].dt.strftime("%b")

# ---------------------------------
# SIDEBAR
# ---------------------------------
st.sidebar.title("📌 Filters")

region = st.sidebar.multiselect(
    "Select Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

# ---------------------------------
# HEADER
# ---------------------------------
st.title("📊 Sales & Revenue Analysis Dashboard")
st.markdown("---")

# ---------------------------------
# KPI CARDS
# ---------------------------------

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = len(filtered_df)
avg_sale = filtered_df["Sales"].mean()

c1, c2, c3, c4 = st.columns(4)

c1.metric("💰 Total Sales", f"₹{total_sales:,.0f}")
c2.metric("📈 Total Profit", f"₹{total_profit:,.0f}")
c3.metric("🛒 Orders", total_orders)
c4.metric("💵 Average Sale", f"₹{avg_sale:,.0f}")

st.markdown("---")

# ---------------------------------
# FIRST ROW
# ---------------------------------

left, right = st.columns(2)

with left:

    monthly_sales = (
        filtered_df.groupby("Month")["Sales"]
        .sum()
        .reindex(
            ["Jan","Feb","Mar","Apr","May","Jun",
             "Jul","Aug","Sep","Oct","Nov","Dec"]
        )
        .fillna(0)
        .reset_index()
    )

    fig1 = px.line(
        monthly_sales,
        x="Month",
        y="Sales",
        markers=True,
        title="Monthly Sales Trend"
    )

    st.plotly_chart(fig1, use_container_width=True)

with right:

    region_sales = (
        filtered_df.groupby("Region")["Sales"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Sales by Region"
    )

    st.plotly_chart(fig2, use_container_width=True)

# ---------------------------------
# SECOND ROW
# ---------------------------------

left, right = st.columns(2)

with left:

    category_sales = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig3 = px.bar(
        category_sales,
        x="Category",
        y="Sales",
        color="Category",
        title="Sales by Category"
    )

    st.plotly_chart(fig3, use_container_width=True)

with right:

    product_sales = (
        filtered_df.groupby("Product")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig4 = px.bar(
        product_sales,
        x="Product",
        y="Sales",
        color="Product",
        title="Top Selling Products"
    )

    st.plotly_chart(fig4, use_container_width=True)

# ---------------------------------
# DATA TABLE
# ---------------------------------

st.markdown("---")

st.subheader("📋 Sales Data")

st.dataframe(filtered_df, use_container_width=True)

# ---------------------------------
# DOWNLOAD BUTTON
# ---------------------------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "📥 Download Filtered Data",
    csv,
    "filtered_sales.csv",
    "text/csv"
)