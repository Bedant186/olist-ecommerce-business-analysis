
import pandas as pd
from pathlib import Path

# ============================================================
# 1. PROJECT SETUP
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

data_path = BASE_DIR / "data"
cleaned_path = BASE_DIR / "cleaned_data"

# Create cleaned_data folder if it does not exist
cleaned_path.mkdir(parents=True, exist_ok=True)


# ============================================================
# 2. LOAD ALL DATASETS
# ============================================================

orders = pd.read_csv(data_path / "olist_orders_dataset.csv")

customers = pd.read_csv(data_path / "olist_customers_dataset.csv")

items = pd.read_csv(data_path / "olist_order_items_dataset.csv")

products = pd.read_csv(data_path / "olist_products_dataset.csv")

payments = pd.read_csv(data_path / "olist_order_payments_dataset.csv")

reviews = pd.read_csv(data_path / "olist_order_reviews_dataset.csv")

sellers = pd.read_csv(data_path / "olist_sellers_dataset.csv")

geolocation = pd.read_csv(data_path / "olist_geolocation_dataset.csv")

category_translation = pd.read_csv(
    data_path / "product_category_name_translation.csv"
)

print("\n========== DATASETS LOADED ==========")

datasets = {
    "Orders": orders,
    "Customers": customers,
    "Items": items,
    "Products": products,
    "Payments": payments,
    "Reviews": reviews,
    "Sellers": sellers,
    "Geolocation": geolocation,
    "Category Translation": category_translation
}

for name, df in datasets.items():
    print(f"{name}: {df.shape}")


# ============================================================
# 3. DATE CONVERSION
# ============================================================

print("\n========== DATE CONVERSION ==========")

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(
        orders[col],
        errors="coerce"
    )

print("\nConverted column types:")
print(orders[date_columns].dtypes)

print("\nMissing values after conversion:")
print(orders[date_columns].isnull().sum())


# ============================================================
# 4. MISSING VALUE ANALYSIS
# ============================================================

print("\n========== MISSING VALUE ANALYSIS ==========")

for name, df in datasets.items():

    print(f"\n{name}")

    missing_values = df.isnull().sum()

    missing_values = missing_values[missing_values > 0]

    if missing_values.empty:
        print("No missing values.")
    else:
        for col, missing in missing_values.items():

            percentage = (missing / len(df)) * 100

            print(
                f"{col}: {missing} missing "
                f"({percentage:.2f}%)"
            )

print("\nNo records deleted because of missing values.")


# ============================================================
# 5. DUPLICATE RECORD ANALYSIS
# ============================================================

print("\n========== DUPLICATE RECORD ANALYSIS ==========")

for name, df in datasets.items():

    print(f"\n{name}")
    print("Total rows:", len(df))
    print("Duplicate rows:", df.duplicated().sum())


# ============================================================
# 6. PRIMARY KEY VALIDATION
# ============================================================

print("\n========== PRIMARY KEY VALIDATION ==========")

key_columns = {
    "Orders": (orders, "order_id"),
    "Customers": (customers, "customer_id"),
    "Products": (products, "product_id"),
    "Sellers": (sellers, "seller_id")
}

for name, (df, column) in key_columns.items():

    print(f"\n{name}")
    print("Total records:", len(df))
    print("Unique IDs:", df[column].nunique())
    print("Duplicate IDs:", df[column].duplicated().sum())


# ============================================================
# 7. FOREIGN KEY VALIDATION
# ============================================================

print("\n========== FOREIGN KEY VALIDATION ==========")

checks = {

    "Customers -> Orders": (
        customers, "customer_id",
        orders, "customer_id"
    ),

    "Items -> Orders": (
        items, "order_id",
        orders, "order_id"
    ),

    "Items -> Products": (
        items, "product_id",
        products, "product_id"
    ),

    "Items -> Sellers": (
        items, "seller_id",
        sellers, "seller_id"
    ),

    "Payments -> Orders": (
        payments, "order_id",
        orders, "order_id"
    ),

    "Reviews -> Orders": (
        reviews, "order_id",
        orders, "order_id"
    )
}

for name, (child, child_col, parent, parent_col) in checks.items():

    unmatched = ~child[child_col].isin(parent[parent_col])

    print(f"\n{name}")
    print("Total records:", len(child))
    print("Unmatched records:", unmatched.sum())


# ============================================================
# 8. GEOLOCATION DATA CLEANING
# ============================================================

print("\n========== GEOLOCATION DATA CLEANING ==========")

print("Original geolocation rows:", len(geolocation))


# ------------------------------------------------------------
# 8.1 Remove exact duplicate records
# ------------------------------------------------------------

geolocation_clean = geolocation.drop_duplicates().copy()

print("\nRows after removing duplicates:",
      len(geolocation_clean))

print("Duplicates remaining:",
      geolocation_clean.duplicated().sum())

print("Rows removed:",
      len(geolocation) - len(geolocation_clean))


# ------------------------------------------------------------
# 8.2 Check ZIP prefix consistency
# ------------------------------------------------------------

zip_consistency = (
    geolocation_clean
    .groupby("geolocation_zip_code_prefix")
    .agg(
        unique_cities=("geolocation_city", "nunique"),
        unique_states=("geolocation_state", "nunique")
    )
    .reset_index()
)

multiple_cities = zip_consistency[
    zip_consistency["unique_cities"] > 1
]

multiple_states = zip_consistency[
    zip_consistency["unique_states"] > 1
]

print("\nZIP prefixes with multiple cities:",
      len(multiple_cities))

print("ZIP prefixes with multiple states:",
      len(multiple_states))


# ------------------------------------------------------------
# 8.3 Select the most common city and state
# ------------------------------------------------------------

def get_mode(series):

    modes = series.mode()

    if not modes.empty:
        return modes.iloc[0]

    return None


# ------------------------------------------------------------
# 8.4 Aggregate geolocation by ZIP prefix
# ------------------------------------------------------------

geolocation_agg = (
    geolocation_clean
    .groupby("geolocation_zip_code_prefix")
    .agg(
        latitude=("geolocation_lat", "mean"),
        longitude=("geolocation_lng", "mean"),
        city=("geolocation_city", get_mode),
        state=("geolocation_state", get_mode),
        coordinate_records=("geolocation_lat", "count")
    )
    .reset_index()
)

print("\n========== GEOLOCATION AGGREGATION ==========")

print("Cleaned records:", len(geolocation_clean))

print("Aggregated ZIP prefixes:", len(geolocation_agg))

print(
    "Duplicate ZIP prefixes remaining:",
    geolocation_agg[
        "geolocation_zip_code_prefix"
    ].duplicated().sum()
)

print("\nSample aggregated records:")

print(geolocation_agg.head().to_string(index=False))


# ------------------------------------------------------------
# 8.5 Verify conflicting ZIP prefixes
# ------------------------------------------------------------

print("\n========== UPDATED CONFLICT ZIP CHECK ==========")

conflict_zip_codes = [
    2116, 4011, 21550, 23056,
    72915, 78557, 79750, 80630
]

conflict_check = geolocation_agg[
    geolocation_agg["geolocation_zip_code_prefix"].isin(
        conflict_zip_codes
    )
]

print(conflict_check.to_string(index=False))


# ============================================================
# 9. SAVE CLEANED DATASETS
# ============================================================

print("\n========== SAVING CLEANED DATASETS ==========")

cleaned_datasets = {

    "orders_clean.csv": orders,

    "customers_clean.csv": customers,

    "order_items_clean.csv": items,

    "products_clean.csv": products,

    "payments_clean.csv": payments,

    "reviews_clean.csv": reviews,

    "sellers_clean.csv": sellers,

    "category_translation_clean.csv": category_translation,

    "geolocation_clean.csv": geolocation_clean,

    "geolocation_aggregated.csv": geolocation_agg
}

for filename, df in cleaned_datasets.items():

    output_path = cleaned_path / filename

    df.to_csv(output_path, index=False)

    print(f"Saved: {filename} | Rows: {len(df)}")


# ============================================================
# 10. FINAL VERIFICATION
# ============================================================

print("\n========== FINAL VERIFICATION ==========")

print("Total cleaned files:", len(cleaned_datasets))

for filename in cleaned_datasets:

    file_path = cleaned_path / filename

    print(
        f"{filename}: "
        f"{'EXISTS' if file_path.exists() else 'MISSING'}"
    )

print("\nDATA CLEANING PIPELINE COMPLETED SUCCESSFULLY!")
