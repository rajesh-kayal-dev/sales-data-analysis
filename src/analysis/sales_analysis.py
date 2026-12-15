import pandas as pd

df = pd.read_csv(
    "data/processed/sales.csv",
    dtype={"InvoiceNo": "str", "StockCode": "str"}
)
# Sales analysis
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

print("\n--- SALES ANALYSIS ---")

# 1. Total revenue
print("\nTotal Revenue:", round(df["Revenue"].sum(), 2))

# 2. Total orders
print("\nTotal Orders:", df["InvoiceNo"].nunique())

# 3. Total customers
print("\nTotal Customers:", df["CustomerID"].nunique())

# 4. Top 10 products by revenue
print("\nTop 10 Products:")
print(
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# 5. Top 10 countries by revenue
print("\nTop 10 Countries:")
print(
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

# Monthly revenue analysis
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\n--- MONTHLY REVENUE ---")
print(monthly_sales)


# Customer revenue analysis
customer_sales = (
    df.dropna(subset=["CustomerID"])
    .groupby("CustomerID")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n--- TOP 10 CUSTOMERS ---")
print(customer_sales.head(10))

print("\n--- CUSTOMER STATISTICS ---")
print("Unique Customers:", df["CustomerID"].nunique())
print("Average Customer Revenue:", round(customer_sales.mean(), 2))
print("Highest Customer Revenue:", round(customer_sales.max(), 2))