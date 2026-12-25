import pandas as pd
import matplotlib.pyplot as plt
import os


# ==========================================
# CREATE CHART FOLDER
# ==========================================

chart_folder = "data/processed/charts"

os.makedirs(chart_folder, exist_ok=True)


# ==========================================
# 31. MONTHLY SALES TREND
# ==========================================

monthly_sales = pd.read_csv(
    "data/processed/monthly_sales.csv"
)

monthly_sales["month"] = pd.to_datetime(
    monthly_sales["month"],
    errors="coerce"
)

monthly_sales = monthly_sales.dropna(
    subset=["month"]
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_sales["month"],
    monthly_sales["total_sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/monthly_sales.png"
)

plt.close()


# ==========================================
# 32. MONTHLY PROFIT TREND
# ==========================================

monthly_profit = pd.read_csv(
    "data/processed/monthly_profit.csv"
)

monthly_profit["month"] = pd.to_datetime(
    monthly_profit["month"],
    errors="coerce"
)

monthly_profit = monthly_profit.dropna(
    subset=["month"]
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_profit["month"],
    monthly_profit["total_profit"],
    marker="o"
)

plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Total Profit")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/monthly_profit.png"
)

plt.close()


# ==========================================
# 33. SALES BY CATEGORY
# ==========================================

sales_category = pd.read_csv(
    "data/processed/sales_category.csv"
)

plt.figure(figsize=(8, 6))

plt.bar(
    sales_category["category"],
    sales_category["total_sales"]
)

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/sales_category.png"
)

plt.close()


# ==========================================
# 34. PROFIT BY CATEGORY
# ==========================================

profit_category = pd.read_csv(
    "data/processed/profit_category.csv"
)

plt.figure(figsize=(8, 6))

plt.bar(
    profit_category["category"],
    profit_category["total_profit"]
)

plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/profit_category.png"
)

plt.close()


# ==========================================
# 35. SALES BY REGION
# ==========================================

sales_region = pd.read_csv(
    "data/processed/sales_region.csv"
)

plt.figure(figsize=(8, 6))

plt.bar(
    sales_region["region"],
    sales_region["total_sales"]
)

plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/sales_region.png"
)

plt.close()


# ==========================================
# 36. PROFIT BY REGION
# ==========================================

profit_region = pd.read_csv(
    "data/processed/profit_region.csv"
)

plt.figure(figsize=(8, 6))

plt.bar(
    profit_region["region"],
    profit_region["total_profit"]
)

plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Total Profit")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/profit_region.png"
)

plt.close()


# ==========================================
# 37. SALES BY CUSTOMER SEGMENT
# ==========================================

sales_segment = pd.read_csv(
    "data/processed/sales_segment.csv"
)

plt.figure(figsize=(8, 6))

plt.bar(
    sales_segment["segment"],
    sales_segment["total_sales"]
)

plt.title("Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/sales_segment.png"
)

plt.close()


# ==========================================
# 38. PROFIT BY CUSTOMER SEGMENT
# ==========================================

profit_segment = pd.read_csv(
    "data/processed/profit_segment.csv"
)

plt.figure(figsize=(8, 6))

plt.bar(
    profit_segment["segment"],
    profit_segment["total_profit"]
)

plt.title("Profit by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Profit")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/profit_segment.png"
)

plt.close()


# ==========================================
# 39. TOP 10 PRODUCTS BY SALES
# ==========================================

top_products = pd.read_csv(
    "data/processed/top_products.csv"
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_products["product_name"],
    top_products["total_sales"]
)

plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Product")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/top_products_sales.png"
)

plt.close()


# ==========================================
# 40. TOP 10 PRODUCTS BY PROFIT
# ==========================================

top_products_profit = pd.read_csv(
    "data/processed/top_products_profit.csv"
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_products_profit["product_name"],
    top_products_profit["total_profit"]
)

plt.title("Top 10 Products by Profit")
plt.xlabel("Total Profit")
plt.ylabel("Product")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/top_products_profit.png"
)

plt.close()


# ==========================================
# 41. TOP 10 CUSTOMERS BY SALES
# ==========================================

top_customers = pd.read_csv(
    "data/processed/top_customers.csv"
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_customers["customer_name"],
    top_customers["total_sales"]
)

plt.title("Top 10 Customers by Sales")
plt.xlabel("Total Sales")
plt.ylabel("Customer")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/top_customers_sales.png"
)

plt.close()


# ==========================================
# 42. TOP 10 CUSTOMERS BY PROFIT
# ==========================================

top_customers_profit = pd.read_csv(
    "data/processed/top_customers_profit.csv"
)

plt.figure(figsize=(12, 7))

plt.barh(
    top_customers_profit["customer_name"],
    top_customers_profit["total_profit"]
)

plt.title("Top 10 Customers by Profit")
plt.xlabel("Total Profit")
plt.ylabel("Customer")

plt.gca().invert_yaxis()

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/top_customers_profit.png"
)

plt.close()


# ==========================================
# 43. YEARLY SALES
# ==========================================

yearly_sales = pd.read_csv(
    "data/processed/yearly_sales.csv"
)

plt.figure(figsize=(8, 6))

plt.plot(
    yearly_sales["year"],
    yearly_sales["total_sales"],
    marker="o"
)

plt.title("Yearly Sales")
plt.xlabel("Year")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/yearly_sales.png"
)

plt.close()


# ==========================================
# 44. YEARLY PROFIT
# ==========================================

yearly_profit = pd.read_csv(
    "data/processed/yearly_profit.csv"
)

plt.figure(figsize=(8, 6))

plt.plot(
    yearly_profit["year"],
    yearly_profit["total_profit"],
    marker="o"
)

plt.title("Yearly Profit")
plt.xlabel("Year")
plt.ylabel("Total Profit")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/yearly_profit.png"
)

plt.close()


# ==========================================
# 45. SALES GROWTH
# ==========================================

sales_growth = pd.read_csv(
    "data/processed/sales_growth.csv"
)

sales_growth = sales_growth.dropna(
    subset=["growth_percentage"]
)

plt.figure(figsize=(8, 6))

plt.bar(
    sales_growth["year"].astype(str),
    sales_growth["growth_percentage"]
)

plt.title("Yearly Sales Growth")
plt.xlabel("Year")
plt.ylabel("Growth (%)")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/sales_growth.png"
)

plt.close()


# ==========================================
# 46. PROFIT GROWTH
# ==========================================

profit_growth = pd.read_csv(
    "data/processed/profit_growth.csv"
)

profit_growth = profit_growth.dropna(
    subset=["growth_percentage"]
)

plt.figure(figsize=(8, 6))

plt.bar(
    profit_growth["year"].astype(str),
    profit_growth["growth_percentage"]
)

plt.title("Yearly Profit Growth")
plt.xlabel("Year")
plt.ylabel("Growth (%)")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/profit_growth.png"
)

plt.close()


# ==========================================
# 47. CATEGORY PROFIT MARGIN
# ==========================================

profit_margin_category = pd.read_csv(
    "data/processed/profit_margin_category.csv"
)

plt.figure(figsize=(8, 6))

plt.bar(
    profit_margin_category["category"],
    profit_margin_category["profit_margin"]
)

plt.title("Profit Margin by Category")
plt.xlabel("Category")
plt.ylabel("Profit Margin (%)")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/profit_margin_category.png"
)

plt.close()


# ==========================================
# 48. REGIONAL PERFORMANCE
# ==========================================

regional_performance = pd.read_csv(
    "data/processed/regional_performance.csv"
)

plt.figure(figsize=(8, 6))

plt.bar(
    regional_performance["region"],
    regional_performance["total_sales"]
)

plt.title("Regional Performance - Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig(
    f"{chart_folder}/regional_performance.png"
)

plt.close()
plt.tight_layout()

plt.savefig(
    "data/processed/monthly_sales_chart.png"
)

plt.show()

print("==========================================")
print("ALL CHARTS CREATED SUCCESSFULLY!")
print("==========================================")