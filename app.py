import streamlit as st
import pandas as pd
import plotly.express as px

# Page config
st.set_page_config(page_title="E-Commerce Analytics", layout="wide")

# Title
st.title("E-Commerce Data Analysis Dashboard")

# Load data
@st.cache_data
def load_data():
    return pd.read_csv("data/cleaned_ecommerce_data.csv")

df = load_data()

# Convert date
df['order_purchase_timestamp'] = pd.to_datetime(df['order_purchase_timestamp'])

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.header("Filters")

category = st.sidebar.multiselect(
    "Product Category",
    df['product_category_name'].dropna().unique()
)

payment = st.sidebar.multiselect(
    "Payment Type",
    df['payment_type'].dropna().unique()
)

state = st.sidebar.multiselect(
    "Customer State",
    df['customer_state'].dropna().unique()
)

if category:
    df = df[df['product_category_name'].isin(category)]

if payment:
    df = df[df['payment_type'].isin(payment)]

if state:
    df = df[df['customer_state'].isin(state)]

# ---------------- KPI METRICS ----------------
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"₹ {df['payment_value'].sum():,.0f}")
col2.metric("Total Orders", df['order_id'].nunique())
col3.metric("Avg Delivery Days", round(df['delivery_days'].mean(), 1))
col4.metric("Total Customers", df['customer_unique_id'].nunique())

st.markdown("---")

# ---------------- CHARTS ----------------
df['month'] = df['order_purchase_timestamp'].dt.to_period("M").astype(str)

# Monthly Revenue
monthly_revenue = df.groupby('month')['payment_value'].sum().reset_index()
fig1 = px.line(monthly_revenue, x='month', y='payment_value',
               title="Monthly Revenue Trend")
st.plotly_chart(fig1, use_container_width=True)

# Orders over time
orders_over_time = df.groupby('month')['order_id'].count().reset_index()
fig2 = px.bar(orders_over_time, x='month', y='order_id',
              title="Orders Over Time")
st.plotly_chart(fig2, use_container_width=True)

# Top 10 Product Categories
top_categories = (
    df.groupby('product_category_name')['payment_value']
    .sum()
    .nlargest(10)
    .reset_index()
)

fig3 = px.bar(top_categories,
              x='product_category_name',
              y='payment_value',
              title="Top 10 Product Categories")
st.plotly_chart(fig3, use_container_width=True)

# Payment Method Distribution
fig4 = px.pie(df,
              names='payment_type',
              values='payment_value',
              title="Payment Method Distribution")
st.plotly_chart(fig4, use_container_width=True)
