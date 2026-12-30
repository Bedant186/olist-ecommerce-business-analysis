
import pandas as pd
import matplotlib.pyplot as plt
import os

# Project path
BASE_DIR = r"C:\Users\bedan\OneDrive\Desktop\1st_data_project\Ecommerce_Business_Analysis"

# Load datasets
items = pd.read_csv(BASE_DIR + r"\cleaned_data\order_items_clean.csv")
products = pd.read_csv(BASE_DIR + r"\cleaned_data\products_clean.csv")
categories = pd.read_csv(BASE_DIR + r"\cleaned_data\category_translation_clean.csv")

# Merge product categories with order items
data = items.merge(products[["product_id", "product_category_name"]], on="product_id", how="left")

# Translate category names into English
data = data.merge(categories, on="product_category_name", how="left")

# Handle missing categories
data["product_category_name_english"] = data["product_category_name_english"].fillna("Unknown")

# Calculate category performance
category_analysis = data.groupby("product_category_name_english").agg(
    total_items_sold=("order_item_id", "count"),
    total_revenue=("price", "sum"),
    average_item_price=("price", "mean")
).reset_index()

category_analysis = category_analysis.sort_values(
    by="total_revenue", ascending=False
)

# Display top 10 categories
print("\nTOP 10 CATEGORIES BY REVENUE")
print(category_analysis.head(10).to_string(index=False))

# Revenue concentration
total_revenue = category_analysis["total_revenue"].sum()
top_5_revenue = category_analysis.head(5)["total_revenue"].sum()

print("\nREVENUE CONCENTRATION")
print("Total product revenue: R$", round(total_revenue, 2))
print("Top 5 category revenue: R$", round(top_5_revenue, 2))
print("Top 5 category contribution:", round(top_5_revenue / total_revenue * 100, 2), "%")

# Create output folder
os.makedirs(BASE_DIR + r"\dashboards", exist_ok=True)

# Chart 1: Top 10 categories by revenue
top_10 = category_analysis.head(10).sort_values("total_revenue")

plt.figure(figsize=(12, 7))
plt.barh(top_10["product_category_name_english"], top_10["total_revenue"])
plt.xlabel("Revenue (R$)")
plt.ylabel("Product Category")
plt.title("Top 10 Product Categories by Revenue")
plt.tight_layout()
plt.savefig(BASE_DIR + r"\dashboards\top_10_categories_revenue.png", dpi=300)
plt.show()

# Chart 2: Top 10 categories by items sold
top_items = category_analysis.sort_values(
    by="total_items_sold", ascending=False
).head(10).sort_values("total_items_sold")

plt.figure(figsize=(12, 7))
plt.barh(top_items["product_category_name_english"], top_items["total_items_sold"])
plt.xlabel("Items Sold")
plt.ylabel("Product Category")
plt.title("Top 10 Product Categories by Items Sold")
plt.tight_layout()
plt.savefig(BASE_DIR + r"\dashboards\top_10_categories_items.png", dpi=300)
plt.show()

# Chart 3: Product price distribution
plt.figure(figsize=(10, 6))
plt.hist(data["price"], bins=50)
plt.xlabel("Product Price (R$)")
plt.ylabel("Number of Items")
plt.title("Product Price Distribution")
plt.tight_layout()
plt.savefig(BASE_DIR + r"\dashboards\product_price_distribution.png", dpi=300)
plt.show()

# Save analysis
category_analysis.to_csv(
    BASE_DIR + r"\cleaned_data\product_category_analysis.csv",
    index=False
)

print("\nProduct and revenue analysis completed successfully!")
