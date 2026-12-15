import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "data/processed/sales.csv",
    dtype={"InvoiceNo": str, "StockCode": str}
)

df["Revenue"] = df["Quantity"] * df["UnitPrice"]
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Monthly revenue
monthly_sales = (
    df.groupby(df["InvoiceDate"].dt.to_period("M"))["Revenue"].sum()
)

monthly_sales.index = monthly_sales.index.astype(str)

monthly_sales.plot(kind="line", marker="o", figsize=(10, 5))

plt.title("Monthly Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/monthly_revenue.png")
plt.show()

# Country-wise revenue
country_sales = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

country_sales.plot(kind="bar", figsize=(10, 5))

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/country_revenue.png")
plt.show()