import pandas as pd


# File paths
input_file = "data/raw/sales.csv"
output_file = "data/processed/sales_cleaned.csv"


# 1. Read raw data
df = pd.read_csv(input_file)

print("Raw data loaded.")
print("Rows:", len(df))


# 2. Remove duplicate rows
df = df.drop_duplicates()


# 3. Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])


# 4. Create useful features
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Year_Month"] = df["Order Date"].dt.to_period("M").astype(str)


# 5. Save cleaned data
df.to_csv(output_file, index=False)

print("Data cleaning completed.")
print("Cleaned rows:", len(df))
print("Saved to:", output_file)