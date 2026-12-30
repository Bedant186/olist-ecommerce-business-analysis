# Brazilian E-Commerce Business Analysis

## Project Overview
An end-to-end data analytics project using the Brazilian Olist E-Commerce dataset to analyze sales performance, customer behaviour, product categories, payment methods, delivery performance and customer reviews.

## Dashboard Preview

### 1. Executive Overview
![Executive Overview](dashboards/executive_overview.png)

### 2. Sales Analysis
![Sales Analysis](dashboards/sales_analysis.png)

### 3. Customer Analysis
![Customer Analysis](dashboards/customer_analysis.png)

### 4. Delivery & Customer Satisfaction
![Delivery Analysis](dashboards/delivery_analysis.png)

## Tools & Technologies
- **SQL (MySQL):** Business analysis, aggregations, joins, CTEs, window functions and customer segmentation.
- **Python:** Pandas, NumPy and Matplotlib for data cleaning and exploratory analysis.
- **Power BI:** Interactive dashboards, data modelling and DAX measures.

## Project Structure
- `data/` – Original datasets (not included in this repository).
- `cleaned_data/` – Cleaned datasets (not included in this repository).
- `notebooks/` – Python data inspection, cleaning and analysis scripts.
- `sql/` – SQL business analysis queries.
- `dashboards/` – Power BI dashboard and PDF export.

## Key Business Findings
- Analysed **99,441 orders** and **96,096 unique customers**.
- Recorded payment value: **R$16.01 million**.
- Product revenue: **R$13.59 million**, excluding freight.
- Average order value: **R$160.99** based on recorded payments.
- Customer repeat-purchase rate: approximately **3.12%** under the SQL analysis definition.
- Health & Beauty was the highest-revenue product category.
- Credit cards accounted for approximately **78.3%** of recorded payment value.
- Cross-state orders had approximately **76% higher average freight per item** than same-state orders.

## Dashboard Pages
1. Executive Overview
2. Sales Analysis
3. Customer Analysis
4. Delivery & Customer Satisfaction

## Analysis Performed
- Sales and revenue trends
- Product category performance
- Customer retention and cohort analysis
- Customer lifetime spending analysis
- RFM customer segmentation
- Payment method analysis
- Seller performance
- Delivery performance
- Customer review analysis
- Market basket analysis

## Dataset
Brazilian E-Commerce Public Dataset by Olist.

Source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

## Important Notes
- Product revenue is calculated using item prices and excludes freight.
- Recorded payment value represents payment records and should not be interpreted as net recognized revenue.
- Customer lifetime value represents observed spending in the available dataset, not predicted future lifetime value.
- The dataset covers historical transactions and is not real-time data.

## Author
Bedant Singhania

GitHub: https://github.com/Bedant186

LinkedIn: https://www.linkedin.com/in/bedantsinghania/