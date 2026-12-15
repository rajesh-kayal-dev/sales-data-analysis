import pandas as pd

df = pd.read_excel("data/raw/online_retail.xlsx")

print("--- DATA CLEANING ANALYSIS ---")

# Duplicate records
print("\nDuplicate Rows:", df.duplicated().sum())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Invalid quantities
print("\nZero or Negative Quantities:")
print((df["Quantity"] <= 0).sum())

# Invalid prices
print("\nZero or Negative Prices:")
print((df["UnitPrice"] <= 0).sum())

# Cancelled transactions
print("\nCancelled Invoices:")
print(df["InvoiceNo"].astype(str).str.startswith("C").sum())

# Empty descriptions
print("\nEmpty Descriptions:")
print(df["Description"].astype(str).str.strip().eq("").sum())

# Unique countries
print("\nCountries:", df["Country"].nunique())