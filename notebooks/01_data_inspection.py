
import pandas as pd
from pathlib import Path

# Find the main project folder automatically
BASE_DIR = Path(__file__).resolve().parent.parent
data_path = BASE_DIR / "data"

# Load datasets
orders = pd.read_csv(data_path / "olist_orders_dataset.csv")
customers = pd.read_csv(data_path / "olist_customers_dataset.csv")
items = pd.read_csv(data_path / "olist_order_items_dataset.csv")
products = pd.read_csv(data_path / "olist_products_dataset.csv")

# Inspect orders dataset
print("\n========== ORDERS DATASET ==========")

print("\nFirst 5 rows:")
print(orders.head())

print("\nDataset shape:")
print(orders.shape)

print("\nColumn information:")
orders.info()

print("\nMissing values:")
print(orders.isnull().sum())


print("\n========== ORDER STATUS ANALYSIS ==========")

print("\nOrder status counts:")
print(orders["order_status"].value_counts())

print("\nMissing delivery dates by order status:")

print(
    orders.groupby("order_status")[
        ["order_approved_at",
         "order_delivered_carrier_date",
         "order_delivered_customer_date"]
    ].apply(lambda x: x.isnull().sum())
)


print("\n========== DELIVERED ORDERS INVESTIGATION ==========")

delivered_orders = orders[
    orders["order_status"] == "delivered"
]

print("Total delivered orders:", len(delivered_orders))

print("\nMissing values in delivered orders:")
print(delivered_orders.isnull().sum())

print("\nRows with missing customer delivery date:")
print(
    delivered_orders[
        delivered_orders["order_delivered_customer_date"].isnull()
    ]
)


# Convert date columns to datetime

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

print("\n========== DATE CONVERSION ==========")

print(orders[date_columns].dtypes)

print("\nEarliest purchase date:")
print(orders["order_purchase_timestamp"].min())

print("\nLatest purchase date:")
print(orders["order_purchase_timestamp"].max())

print("\n========== DUPLICATE CHECK ==========")

print("Total duplicate rows:", orders.duplicated().sum())

print("Duplicate order IDs:", orders["order_id"].duplicated().sum())

print("Unique order IDs:", orders["order_id"].nunique())

print("\n========== TABLE SIZE CHECK ==========")

tables = {
    "customers": customers,
    "items": items,
    "products": products
}

for name, df in tables.items():
    print(f"\n{name.upper()}")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])
    print("Duplicate rows:", df.duplicated().sum())

    print("\n========== PRODUCT DUPLICATE CHECK ==========")

print("Duplicate rows:", products.duplicated().sum())

print("Unique product IDs:", products["product_id"].nunique())

print("Total product IDs:", len(products))

print("\n========== ITEMS KEY CHECK ==========")

print("Unique order IDs:", items["order_id"].nunique())

print("Unique product IDs:", items["product_id"].nunique())

print("Total item records:", len(items))

print("\nItems per order:")
print(items.groupby("order_id").size().describe())

payments = pd.read_csv(data_path / "olist_order_payments_dataset.csv")

print("\n========== PAYMENTS TABLE ==========")

print("Rows:", payments.shape[0])
print("Columns:", payments.shape[1])

print("\nColumn names:")
print(payments.columns.tolist())

print("\nPayment types:")
print(payments["payment_type"].value_counts())

print("\nPayment value summary:")
print(payments["payment_value"].describe())

print("\n========== PAYMENT KEY CHECK ==========")

print("Total payment records:", len(payments))

print("Unique order IDs:", payments["order_id"].nunique())

print("Duplicate rows:", payments.duplicated().sum())

print("\nPayment records per order:")
print(payments.groupby("order_id").size().describe())

print("\n========== ORDERS WITHOUT PAYMENTS ==========")

orders_without_payments = orders[
    ~orders["order_id"].isin(payments["order_id"])
]

print("Orders without payments:", len(orders_without_payments))

print("\nOrder details:")
print(
    orders_without_payments[
        ["order_id", "order_status", "order_purchase_timestamp"]
    ]
)

order_id = "bfbd0f9bdef84302105ad712db648a6c"

print("\n========== INVESTIGATING ORDER ==========")

print("\nOrder details:")
print(orders[orders["order_id"] == order_id])

print("\nOrder items:")
print(items[items["order_id"] == order_id])

print("\nPayment records:")
print(payments[payments["order_id"] == order_id])

reviews = pd.read_csv(data_path / "olist_order_reviews_dataset.csv")

print("\n========== REVIEWS TABLE ==========")

print("Rows:", reviews.shape[0])
print("Columns:", reviews.shape[1])

print("\nColumn names:")
print(reviews.columns.tolist())

print("\nReview score distribution:")
print(reviews["review_score"].value_counts().sort_index())

print("\nMissing values:")
print(reviews.isnull().sum())

print("\n========== CUSTOMER SATISFACTION ==========")

print("Total reviews:", len(reviews))

print("Average review score:", round(reviews["review_score"].mean(), 2))

print(
    "Positive reviews (%):",
    round((reviews["review_score"] >= 4).mean() * 100, 2)
)

print(
    "Negative reviews (%):",
    round((reviews["review_score"] <= 2).mean() * 100, 2)
)

sellers = pd.read_csv(data_path / "olist_sellers_dataset.csv")

print("\n========== SELLERS TABLE ==========")

print("Rows:", sellers.shape[0])
print("Columns:", sellers.shape[1])

print("\nColumn names:")
print(sellers.columns.tolist())

print("\nMissing values:")
print(sellers.isnull().sum())

print("\nUnique seller IDs:", sellers["seller_id"].nunique())

print("Duplicate rows:", sellers.duplicated().sum())

category_translation = pd.read_csv(
    data_path / "product_category_name_translation.csv"
)

print("\n========== CATEGORY TRANSLATION ==========")

print("Rows:", category_translation.shape[0])
print("Columns:", category_translation.shape[1])

print("\nColumn names:")
print(category_translation.columns.tolist())

print("\nMissing values:")
print(category_translation.isnull().sum())

print("\nFirst 10 records:")
print(category_translation.head(10))

geolocation = pd.read_csv(data_path / "olist_geolocation_dataset.csv")

print("\n========== GEOLOCATION TABLE ==========")

print("Rows:", geolocation.shape[0])
print("Columns:", geolocation.shape[1])

print("\nColumn names:")
print(geolocation.columns.tolist())

print("\nMissing values:")
print(geolocation.isnull().sum())

print("\nDuplicate rows:", geolocation.duplicated().sum())

print("\nFirst 5 records:")
print(geolocation.head())

print("\n========== GEOLOCATION ANALYSIS ==========")

print(
    "Unique ZIP-code prefixes:",
    geolocation["geolocation_zip_code_prefix"].nunique()
)

print("\nRecords per ZIP-code prefix:")
print(
    geolocation.groupby("geolocation_zip_code_prefix")
    .size()
    .describe()
)

print("\nExact duplicate percentage:")
print(
    round(
        geolocation.duplicated().mean() * 100, 2
    ),
    "%"
)

print("\n========== CUSTOMER ID ANALYSIS ==========")

print("Total customer records:", len(customers))

print("Unique customer IDs:", customers["customer_id"].nunique())

print("Unique actual customers:", customers["customer_unique_id"].nunique())

print(
    "Customer records with repeated actual customers:",
    customers["customer_unique_id"].duplicated().sum()
)

print("\n========== REPEAT CUSTOMER ANALYSIS ==========")

customer_orders = customers.groupby(
    "customer_unique_id"
).size()

print("One-time customers:", (customer_orders == 1).sum())

print("Repeat customers:", (customer_orders > 1).sum())

print(
    "Repeat customer percentage:",
    round((customer_orders > 1).mean() * 100, 2),
    "%"
)

print("\nOrders per customer:")
print(customer_orders.describe())

print("\n========== ORDERS WITHOUT ITEMS ==========")

orders_without_items = orders[
    ~orders["order_id"].isin(items["order_id"])
]

print("Orders without item records:", len(orders_without_items))

print("\nOrder status distribution:")
print(orders_without_items["order_status"].value_counts())

print("\nPercentage by status:")
print(
    orders_without_items["order_status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print("\n========== INVESTIGATE 8 ORDERS ==========")

unusual_orders = orders_without_items[
    ~orders_without_items["order_status"].isin(
        ["unavailable", "canceled"]
    )
]

print(
    unusual_orders[
        [
            "order_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_customer_date"
        ]
    ].to_string(index=False)
)

print("\n========== PAYMENT CHECK FOR 8 ORDERS ==========")

payment_check = unusual_orders[
    ["order_id", "order_status"]
].merge(
    payments.groupby("order_id")["payment_value"]
    .sum()
    .reset_index(),
    on="order_id",
    how="left"
)

print(payment_check.to_string(index=False))

print("\n========== PAYMENT DETAILS FOR 8 ORDERS ==========")

payment_details = payments[
    payments["order_id"].isin(unusual_orders["order_id"])
]

print(
    payment_details[
        [
            "order_id",
            "payment_sequential",
            "payment_type",
            "payment_installments",
            "payment_value"
        ]
    ].to_string(index=False)
)