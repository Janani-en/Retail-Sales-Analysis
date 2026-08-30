# ============================================================
# RETAIL SALES ANALYTICS DASHBOARD
# Python + Pandas + Matplotlib + Seaborn + Streamlit
# ============================================================

import os
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Retail Sales Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

sns.set_theme(style="whitegrid")


# ============================================================
# 2. LOAD CLEANED DATASET
# ============================================================

# Find the main project folder automatically
BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

# Build the correct path to the CSV file
DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "cleaned_retail_sales.csv"
)

# Check whether file exists
if not os.path.exists(DATA_PATH):

    st.error(" Cleaned dataset not found!")

    st.write("Expected file location:")
    st.code(DATA_PATH)

    st.stop()

# Load dataset
df = pd.read_csv(DATA_PATH)

# Convert date column
df["order_date"] = pd.to_datetime(
    df["order_date"],
    errors="coerce"
)


# ============================================================
# 3. SIDEBAR
# ============================================================

st.sidebar.title(" Retail Analytics")

st.sidebar.markdown(
    "### Dashboard Filters"
)

st.sidebar.markdown(
    "Use the filters below to explore sales performance."
)


# Region filter
region_list = sorted(
    df["region"].dropna().unique()
)

selected_regions = st.sidebar.multiselect(
    "Select Region",
    region_list,
    default=region_list
)


# Product category filter
category_list = sorted(
    df["product_category"].dropna().unique()
)

selected_categories = st.sidebar.multiselect(
    " Select Product Category",
    category_list,
    default=category_list
)


# ============================================================
# 4. APPLY FILTERS
# ============================================================

filtered_df = df[
    (df["region"].isin(selected_regions)) &
    (df["product_category"].isin(selected_categories))
].copy()


# ============================================================
# 5. DASHBOARD HEADER
# ============================================================

st.title(" Retail Sales Analytics Dashboard")

st.markdown(
    "### Sales, Profit, Product & Customer Performance"
)

st.caption(
    "Interactive dashboard created using Python, Pandas, "
    "Matplotlib, Seaborn and Streamlit."
)

st.divider()


# ============================================================
# 6. KPI CALCULATIONS
# ============================================================

total_sales = filtered_df["sales_amount"].sum()

total_profit = filtered_df["profit"].sum()

total_orders = len(filtered_df)

average_order_value = (
    filtered_df["sales_amount"].mean()
    if len(filtered_df) > 0
    else 0
)

average_satisfaction = (
    filtered_df["customer_satisfaction"].mean()
    if len(filtered_df) > 0
    else 0
)

return_rate = (
    filtered_df["return_flag"]
    .eq(True)
    .mean()
    * 100
    if len(filtered_df) > 0
    else 0
)


# ============================================================
# 7. KPI CARDS
# ============================================================

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.metric(
        " Total Sales",
        f"₹{total_sales:,.0f}"
    )

with col2:
    st.metric(
        " Total Profit",
        f"₹{total_profit:,.0f}"
    )

with col3:
    st.metric(
        " Total Orders",
        f"{total_orders:,}"
    )

with col4:
    st.metric(
        " Avg Satisfaction",
        f"{average_satisfaction:.2f}/5"
    )

with col5:
    st.metric(
        " Return Rate",
        f"{return_rate:.2f}%"
    )


st.divider()


# ============================================================
# 8. MONTHLY SALES TREND
# ============================================================

st.subheader(" Monthly Sales Trend")

monthly_sales = (
    filtered_df
    .dropna(subset=["order_date"])
    .groupby(
        filtered_df.dropna(
            subset=["order_date"]
        )["order_date"].dt.to_period("M")
    )["sales_amount"]
    .sum()
)

fig, ax = plt.subplots(
    figsize=(14, 5)
)

ax.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

ax.set_title(
    "Monthly Sales Trend",
    fontsize=16
)

ax.set_xlabel("Month")

ax.set_ylabel("Total Sales")

plt.xticks(
    rotation=45,
    ha="right"
)

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)


# ============================================================
# 9. SALES BY PRODUCT CATEGORY
# ============================================================

col1, col2 = st.columns(2)

with col1:

    st.subheader(" Sales by Product Category")

    category_sales = (
        filtered_df
        .groupby("product_category")["sales_amount"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.barplot(
        x=category_sales.values,
        y=category_sales.index,
        ax=ax
    )

    ax.set_title(
        "Sales by Product Category"
    )

    ax.set_xlabel("Total Sales")

    ax.set_ylabel("Category")

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# 10. PROFIT BY PRODUCT CATEGORY
# ============================================================

with col2:

    st.subheader(" Profit by Product Category")

    category_profit = (
        filtered_df
        .groupby("product_category")["profit"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.barplot(
        x=category_profit.values,
        y=category_profit.index,
        ax=ax
    )

    ax.set_title(
        "Profit by Product Category"
    )

    ax.set_xlabel("Total Profit")

    ax.set_ylabel("Category")

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# 11. SALES BY REGION
# ============================================================

col1, col2 = st.columns(2)

with col1:

    st.subheader("Sales by Region")

    region_sales = (
        filtered_df
        .groupby("region")["sales_amount"]
        .sum()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.barplot(
        x=region_sales.values,
        y=region_sales.index,
        ax=ax
    )

    ax.set_title(
        "Sales by Region"
    )

    ax.set_xlabel("Total Sales")

    ax.set_ylabel("Region")

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# 12. PAYMENT METHOD DISTRIBUTION
# ============================================================

with col2:

    st.subheader(" Payment Methods")

    payment_counts = (
        filtered_df["payment_method"]
        .value_counts()
    )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    ax.pie(
        payment_counts.values,
        labels=payment_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.set_title(
        "Payment Method Distribution"
    )

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# 13. TOP 10 PRODUCTS
# ============================================================

st.subheader(" Top 10 Products by Sales")

top_products = (
    filtered_df
    .groupby("product_name")["sales_amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(
    figsize=(12, 6)
)

sns.barplot(
    x=top_products.values,
    y=top_products.index,
    ax=ax
)

ax.set_title(
    "Top 10 Products by Sales",
    fontsize=16
)

ax.set_xlabel("Total Sales")

ax.set_ylabel("Product")

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)


# ============================================================
# 14. TOP 10 CITIES
# ============================================================

st.subheader(" Top 10 Cities by Sales")

top_cities = (
    filtered_df
    .groupby("city")["sales_amount"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig, ax = plt.subplots(
    figsize=(12, 6)
)

sns.barplot(
    x=top_cities.values,
    y=top_cities.index,
    ax=ax
)

ax.set_title(
    "Top 10 Cities by Sales",
    fontsize=16
)

ax.set_xlabel("Total Sales")

ax.set_ylabel("City")

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)


# ============================================================
# 15. CUSTOMER SATISFACTION
# ============================================================

col1, col2 = st.columns(2)

with col1:

    st.subheader(" Customer Satisfaction")

    satisfaction = (
        filtered_df[
            "customer_satisfaction"
        ]
        .value_counts()
        .sort_index()
    )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.barplot(
        x=satisfaction.index,
        y=satisfaction.values,
        ax=ax
    )

    ax.set_title(
        "Customer Satisfaction Distribution"
    )

    ax.set_xlabel(
        "Satisfaction Rating"
    )

    ax.set_ylabel(
        "Number of Customers"
    )

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# 16. RETURN ANALYSIS
# ============================================================

with col2:

    st.subheader(" Return Analysis")

    return_counts = (
        filtered_df["return_flag"]
        .value_counts()
    )

    fig, ax = plt.subplots(
        figsize=(8, 5)
    )

    sns.barplot(
        x=return_counts.index.astype(str),
        y=return_counts.values,
        ax=ax
    )

    ax.set_title(
        "Return Distribution"
    )

    ax.set_xlabel(
        "Returned"
    )

    ax.set_ylabel(
        "Number of Orders"
    )

    plt.tight_layout()

    st.pyplot(fig)

    plt.close(fig)


# ============================================================
# 17. SALES VS PROFIT
# ============================================================

st.subheader(" Sales vs Profit")

fig, ax = plt.subplots(
    figsize=(12, 6)
)

sns.scatterplot(
    data=filtered_df,
    x="sales_amount",
    y="profit",
    ax=ax
)

ax.set_title(
    "Sales Amount vs Profit",
    fontsize=16
)

ax.set_xlabel(
    "Sales Amount"
)

ax.set_ylabel(
    "Profit"
)

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)


# ============================================================
# 18. CORRELATION HEATMAP
# ============================================================

st.subheader(" Correlation Analysis")

numeric_columns = filtered_df.select_dtypes(
    include=np.number
).columns

correlation = filtered_df[
    numeric_columns
].corr()

fig, ax = plt.subplots(
    figsize=(12, 8)
)

sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    ax=ax
)

ax.set_title(
    "Correlation Heatmap"
)

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)


# ============================================================
# 19. KEY BUSINESS INSIGHTS
# ============================================================

st.subheader(" Key Business Insights")

if len(filtered_df) > 0:

    best_category = (
        filtered_df
        .groupby("product_category")[
            "sales_amount"
        ]
        .sum()
        .idxmax()
    )

    best_product = (
        filtered_df
        .groupby("product_name")[
            "sales_amount"
        ]
        .sum()
        .idxmax()
    )

    best_region = (
        filtered_df
        .groupby("region")[
            "sales_amount"
        ]
        .sum()
        .idxmax()
    )

    best_city = (
        filtered_df
        .groupby("city")[
            "sales_amount"
        ]
        .sum()
        .idxmax()
    )

    insight1, insight2 = st.columns(2)

    with insight1:

        st.info(
            f" **Best Product Category:** "
            f"{best_category}"
        )

        st.info(
            f" **Top Product:** "
            f"{best_product}"
        )

    with insight2:

        st.info(
            f" **Best Region:** "
            f"{best_region}"
        )

        st.info(
            f" **Top City:** "
            f"{best_city}"
        )


# ============================================================
# 20. CLEANED DATASET
# ============================================================

st.subheader(" Cleaned Dataset")

with st.expander(
    "Click here to view the cleaned data"
):

    st.write(
        f"Total records: "
        f"**{len(filtered_df):,}**"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True
    )


# ============================================================
# 21. DOWNLOAD BUTTON
# ============================================================

st.subheader("Download Data")

csv_data = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label=" Download Filtered Dataset",
    data=csv_data,
    file_name="filtered_retail_sales.csv",
    mime="text/csv"
)


# ============================================================
# 22. FOOTER
# ============================================================

st.divider()

st.caption(
    "Retail Sales Data Cleaning & Visualization Project | "
    "Python • Pandas • Matplotlib • Seaborn • Streamlit"
)