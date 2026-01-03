import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('default')
orders = pd.read_csv('data/olist_orders_dataset.csv')
customers = pd.read_csv('data/olist_customers_dataset.csv')
order_items = pd.read_csv('data/olist_order_items_dataset.csv')
products = pd.read_csv('data/olist_products_dataset.csv')
payments = pd.read_csv('data/olist_order_payments_dataset.csv')
print(orders.head())
print(orders.info())
print(orders.isnull().sum())
date_cols = [
    'order_purchase_timestamp',
    'order_delivered_customer_date',
    'order_estimated_delivery_date'
]

for col in date_cols:
    orders[col] = pd.to_datetime(orders[col])
df = orders.merge(customers, on='customer_id', how='left')
df = df.merge(order_items, on='order_id', how='left')
df = df.merge(products, on='product_id', how='left')
df = df.merge(payments, on='order_id', how='left')

print(df.shape)
df = df[df['order_status'] == 'delivered']

df['product_category_name'].fillna('Unknown', inplace=True)
df['payment_value'].fillna(0, inplace=True)
df['delivery_days'] = (
    df['order_delivered_customer_date'] -
    df['order_purchase_timestamp']
).dt.days

df['order_month'] = df['order_purchase_timestamp'].dt.to_period('M')
monthly_sales = df.groupby('order_month')['payment_value'].sum()

monthly_sales.plot(figsize=(10,5))
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.show()
top_categories = (
    df.groupby('product_category_name')['payment_value']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

top_categories.plot(kind='bar', figsize=(10,5))
plt.title('Top 10 Product Categories by Revenue')
plt.ylabel('Revenue')
plt.show()
sns.histplot(df['delivery_days'], bins=30)
plt.title('Delivery Time Distribution')
plt.xlabel('Days')
plt.show()
df['payment_type'].value_counts().plot(
    kind='pie', autopct='%1.1f%%', figsize=(6,6)
)
plt.title('Payment Type Distribution')
plt.ylabel('')
plt.show()
df.to_csv('data/cleaned_ecommerce_data.csv', index=False)
print("Cleaned data saved successfully")
