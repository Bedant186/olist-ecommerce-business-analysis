
import pandas as pd
import os

# Project path
BASE_DIR = r"C:\Users\bedan\OneDrive\Desktop\1st_data_project\Ecommerce_Business_Analysis"

# Load cleaned datasets
orders = pd.read_csv(BASE_DIR + r"\cleaned_data\orders_clean.csv")
customers = pd.read_csv(BASE_DIR + r"\cleaned_data\customers_clean.csv")
payments = pd.read_csv(BASE_DIR + r"\cleaned_data\payments_clean.csv")

# Keep delivered orders only
delivered_orders = orders[
    orders["order_status"] == "delivered"
].copy()

# Aggregate payments at order level
order_payments = payments.groupby("order_id", as_index=False)[
    "payment_value"
].sum()

# Join orders with customer IDs
customer_orders = delivered_orders.merge(
    customers[["customer_id", "customer_unique_id"]],
    on="customer_id",
    how="left"
)

# Join aggregated payments
customer_orders = customer_orders.merge(
    order_payments,
    on="order_id",
    how="left"
)

# Exclude orders without recorded payment values
customer_orders = customer_orders.dropna(subset=["payment_value"])

# Calculate customer lifetime value (observed spend)
customer_clv = customer_orders.groupby(
    "customer_unique_id"
).agg(
    total_spent=("payment_value", "sum"),
    total_orders=("order_id", "nunique"),
    average_order_value=("payment_value", "mean")
).reset_index()

# Overall CLV summary
print("\nCUSTOMER LIFETIME VALUE SUMMARY")
print("--------------------------------")
print("Total customers:", len(customer_clv))
print("Average customer spend: R$", round(customer_clv["total_spent"].mean(), 2))
print("Median customer spend: R$", round(customer_clv["total_spent"].median(), 2))
print("Highest customer spend: R$", round(customer_clv["total_spent"].max(), 2))

# Customer spending segments
customer_clv["customer_segment"] = pd.cut(
    customer_clv["total_spent"],
    bins=[0, 100, 500, 1000, float("inf")],
    labels=["Low Value", "Medium Value", "High Value", "Very High Value"]
)

print("\nCUSTOMER VALUE SEGMENTS")
print(customer_clv["customer_segment"].value_counts().sort_index())

# Top 10 customers
top_customers = customer_clv.sort_values(
    by="total_spent",
    ascending=False
).head(10)

print("\nTOP 10 CUSTOMERS")
print(top_customers.to_string(index=False))

# Save results
customer_clv.to_csv(
    BASE_DIR + r"\cleaned_data\customer_lifetime_value.csv",
    index=False
)

print("\nCustomer lifetime value analysis completed successfully!")
