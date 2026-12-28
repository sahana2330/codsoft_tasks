

# =====================================================
# SALES PERFORMANCE DASHBOARD
# Interactive Data Visualization Project
# =====================================================

import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# =====================================================
# CUSTOM CSS DESIGN
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

.main-title {
    font-size: 36px;
    font-weight: bold;
    color: #17365D;
    text-align: center;
}

.subtitle {
    font-size: 16px;
    color: #64748b;
    text-align: center;
}

.metric-card {
    background-color: white;
    padding: 20px;
    border-radius: 12px;
    border-left: 5px solid #2563eb;
    box-shadow: 0px 2px 8px rgba(0,0,0,0.08);
    text-align: center;
}

.metric-label {
    color: #64748b;
    font-size: 15px;
}

.metric-value {
    color: #17365D;
    font-size: 25px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# LOAD DATASET
# =====================================================

@st.cache_data
def load_data():
    df = pd.read_csv("dataset.csv", encoding="latin1")

    df["Order Date"] = pd.to_datetime(
        df["Order Date"], format="mixed"
    )

    return df

df = load_data()

# =====================================================
# DASHBOARD HEADER
# =====================================================

st.markdown(
    '<p class="main-title">📊 SALES PERFORMANCE DASHBOARD</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Interactive Business Analytics and Data Visualization</p>',
    unsafe_allow_html=True
)

st.markdown("---")

# =====================================================
# SIDEBAR FILTERS
# =====================================================

st.sidebar.title("🎯 Dashboard Filters")

st.sidebar.markdown("Select your preferred options.")

regions = sorted(df["Region"].dropna().unique())

categories = sorted(df["Category"].dropna().unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

selected_categories = st.sidebar.multiselect(
    "Select Category",
    categories,
    default=categories
)

# =====================================================
# FILTER DATA
# =====================================================

filtered_df = df[
    (df["Region"].isin(selected_regions)) &
    (df["Category"].isin(selected_categories))
].copy()

# =====================================================
# EMPTY FILTER CHECK
# =====================================================

if filtered_df.empty:

    st.warning("No data available. Please select a region and category.")

    st.stop()

# =====================================================
# KPI CALCULATIONS
# =====================================================

total_sales = filtered_df["Sales"].sum()

total_profit = filtered_df["Profit"].sum()

total_orders = filtered_df["Order ID"].nunique()

total_quantity = filtered_df["Quantity"].sum()

# =====================================================
# KPI CARDS
# =====================================================

st.subheader("📌 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">💰 Total Sales</div>
            <div class="metric-value">${total_sales:,.2f}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">📈 Total Profit</div>
            <div class="metric-value">${total_profit:,.2f}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">📦 Total Orders</div>
            <div class="metric-value">{total_orders:,}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">🛒 Total Quantity</div>
            <div class="metric-value">{total_quantity:,}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

st.markdown("---")

# =====================================================
# BAR CHART - SALES BY CATEGORY
# =====================================================

st.subheader("📊 Sales by Product Category")

category_sales = (
    filtered_df.groupby("Category", as_index=False)["Sales"]
    .sum()
)

fig1 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    text_auto=".2s",
    title="Total Sales by Product Category",
    color_discrete_sequence=px.colors.qualitative.Set2
)

fig1.update_layout(
    template="plotly_white",
    height=400,
    showlegend=False
)

st.plotly_chart(fig1, use_container_width=True)

# =====================================================
# LINE CHART - MONTHLY SALES
# =====================================================

st.subheader("📈 Monthly Sales Trend")

monthly_sales = (
    filtered_df.groupby(
        filtered_df["Order Date"].dt.to_period("M")
    )["Sales"]
    .sum()
    .reset_index()
)

monthly_sales["Order Date"] = (
    monthly_sales["Order Date"].astype(str)
)

fig2 = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    markers=True,
    title="Monthly Sales Performance",
    color_discrete_sequence=["#2563eb"]
)

fig2.update_layout(
    template="plotly_white",
    height=400
)

st.plotly_chart(fig2, use_container_width=True)

# =====================================================
# TWO COLUMN LAYOUT
# =====================================================

col1, col2 = st.columns(2)

# =====================================================
# PIE CHART - REGIONAL SALES
# =====================================================

with col1:

    st.subheader("🌍 Sales by Region")

    region_sales = (
        filtered_df.groupby("Region", as_index=False)["Sales"]
        .sum()
    )

    fig3 = px.pie(
        region_sales,
        names="Region",
        values="Sales",
        title="Regional Sales Distribution",
        hole=0.35
    )

    fig3.update_layout(
        template="plotly_white",
        height=420
    )

    st.plotly_chart(fig3, use_container_width=True)

# =====================================================
# HISTOGRAM - PROFIT DISTRIBUTION
# =====================================================

with col2:

    st.subheader("📉 Profit Distribution")

    fig4 = px.histogram(
        filtered_df,
        x="Profit",
        nbins=30,
        title="Profit Distribution",
        color_discrete_sequence=["#16a085"]
    )

    fig4.update_layout(
        template="plotly_white",
        height=420
    )

    st.plotly_chart(fig4, use_container_width=True)

# =====================================================
# SCATTER PLOT - SALES VS PROFIT
# =====================================================

st.subheader("🔍 Sales vs Profit Analysis")

fig5 = px.scatter(
    filtered_df,
    x="Sales",
    y="Profit",
    color="Category",
    hover_data=["Product Name", "Region"],
    title="Relationship Between Sales and Profit",
    opacity=0.65
)

fig5.update_layout(
    template="plotly_white",
    height=500
)

st.plotly_chart(fig5, use_container_width=True)

# =====================================================
# DATA TABLE
# =====================================================

st.subheader("📋 Sales Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=350
)

# =====================================================
# FINAL INSIGHTS
# =====================================================

st.markdown("---")

st.subheader("💡 Business Insights")

best_category = (
    filtered_df.groupby("Category")["Sales"]
    .sum()
    .idxmax()
)

best_region = (
    filtered_df.groupby("Region")["Sales"]
    .sum()
    .idxmax()
)

col1, col2 = st.columns(2)

col1.info(f"Best Selling Category: {best_category}")

col2.info(f"Highest Sales Region: {best_region}")

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    "<center>Sales Performance Dashboard | "
    "Python • Pandas • Plotly • Streamlit</center>",
    unsafe_allow_html=True
)

st.success("Dashboard Loaded Successfully!")
