
import pandas as pd
import numpy as np

# 1. Set project path
BASE_DIR = r"C:\Users\bedan\OneDrive\Desktop\1st_data_project\Ecommerce_Business_Analysis"

# 2. Load existing cleaned datasets
orders = pd.read_csv(
    BASE_DIR + r"\cleaned_data\orders_clean.csv"
)

customers = pd.read_csv(
    BASE_DIR + r"\cleaned_data\customers_clean.csv"
)

# 3. Convert purchase timestamp to datetime
orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

# 4. Keep delivered orders only
orders = orders[
    orders["order_status"] == "delivered"
].copy()

# 5. Connect orders with unique customer IDs
df = orders.merge(
    customers[["customer_id", "customer_unique_id"]],
    on="customer_id",
    how="left"
)

# 6. Extract purchase month
df["order_month"] = (
    df["order_purchase_timestamp"].dt.to_period("M")
)

# 7. Find each customer's first purchase month
df["cohort_month"] = (
    df.groupby("customer_unique_id")["order_month"]
    .transform("min")
)

# 8. Calculate months since first purchase
df["cohort_index"] = (
    (df["order_month"].dt.year - df["cohort_month"].dt.year) * 12
    + (df["order_month"].dt.month - df["cohort_month"].dt.month)
    + 1
)

# 9. Count unique customers in each cohort
cohort_data = (
    df.groupby(["cohort_month", "cohort_index"])
    ["customer_unique_id"]
    .nunique()
    .reset_index()
)

# 10. Create retention table
cohort_table = cohort_data.pivot(
    index="cohort_month",
    columns="cohort_index",
    values="customer_unique_id"
)

# 11. Calculate retention percentages
cohort_sizes = cohort_table.iloc[:, 0]

retention_table = cohort_table.divide(
    cohort_sizes,
    axis=0
) * 100

print("\nCUSTOMER COHORT TABLE:")
print(cohort_table)

print("\nCUSTOMER RETENTION (%):")
print(retention_table.round(2))

# 12. Save results
cohort_table.to_csv(
    BASE_DIR + r"\cleaned_data\cohort_counts.csv"
)

retention_table.to_csv(
    BASE_DIR + r"\cleaned_data\cohort_retention.csv"
)

print("\nCohort analysis completed successfully!")


import matplotlib.pyplot as plt

# Create cohort retention heatmap
plt.figure(figsize=(16, 9))

plt.imshow(
    retention_table,
    aspect="auto",
    cmap="YlGnBu",
    vmin=0,
    vmax=20
)

plt.colorbar(label="Customer Retention (%)")

plt.xticks(
    range(len(retention_table.columns)),
    retention_table.columns
)

plt.yticks(
    range(len(retention_table.index)),
    retention_table.index.astype(str)
)

plt.xlabel("Months Since First Purchase")
plt.ylabel("Customer Acquisition Month")

plt.title("Olist Customer Cohort Retention Analysis")

plt.tight_layout()

plt.savefig(
    BASE_DIR + r"\dashboards\cohort_retention_heatmap.png",
    dpi=300
)

plt.show()
