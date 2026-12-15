import pandas as pd

# Load raw dataset
df = pd.read_excel("data/raw/online_retail.xlsx")

# Remove exact duplicate rows
df = df.drop_duplicates()

# Remove rows with missing product descriptions
df = df.dropna(subset=["Description"])

# Remove rows with invalid prices
df = df[df["UnitPrice"] > 0]

# Keep CustomerID missing values for now
# Keep negative quantities for returns analysis

# Save cleaned dataset
df.to_csv("data/processed/cleaned_retail.csv", index=False)

print("Data cleaning completed!")
print("Original records: 541909")
print("Cleaned records:", len(df))
print("Remaining duplicates:", df.duplicated().sum())
print("Remaining missing values:")
print(df.isnull().sum())


# Validate cleaned dataset
cleaned_df = pd.read_csv("data/processed/cleaned_retail.csv")

print("\n--- CLEANED DATA VALIDATION ---")
print("Dataset Shape:", cleaned_df.shape)
print("Duplicate Rows:", cleaned_df.duplicated().sum())
print("Missing Values:\n", cleaned_df.isnull().sum())
print("Invalid Prices:", (cleaned_df["UnitPrice"] <= 0).sum())
print("Negative Quantities:", (cleaned_df["Quantity"] < 0).sum())



# Separate sales and returns
sales_df = cleaned_df[cleaned_df["Quantity"] > 0]
returns_df = cleaned_df[cleaned_df["Quantity"] < 0]

print("\n--- SALES AND RETURNS ---")
print("Sales records:", len(sales_df))
print("Return records:", len(returns_df))
print("Total sales quantity:", sales_df["Quantity"].sum())
print("Total returned quantity:", abs(returns_df["Quantity"].sum()))

# Save separately
sales_df.to_csv("data/processed/sales.csv", index=False)
returns_df.to_csv("data/processed/returns.csv", index=False)


# Calculate sales revenue
sales_df["Revenue"] = sales_df["Quantity"] * sales_df["UnitPrice"]

print("\n--- REVENUE ANALYSIS ---")
print("Total Revenue:", round(sales_df["Revenue"].sum(), 2))
print("Average Order Value:", round(
    sales_df.groupby("InvoiceNo")["Revenue"].sum().mean(), 2
))

# Save sales data with revenue
sales_df.to_csv("data/processed/sales.csv", index=False)