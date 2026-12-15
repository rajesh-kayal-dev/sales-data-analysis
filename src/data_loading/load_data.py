import pandas as pd

file_path = "data/raw/online_retail.xlsx"

df = pd.read_excel(file_path)

print("\n--- DATASET QUALITY REPORT ---")

print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. Missing Values:")
print(df.isnull().sum())

print("\n3. Missing Value Percentage:")
print((df.isnull().mean() * 100).round(2))

print("\n4. Duplicate Rows:")
print(df.duplicated().sum())

print("\n5. Data Types:")
print(df.dtypes)

print("\n6. Statistical Summary:")
print(df.describe(include="all"))

print("\n7. Unique Values Per Column:")
print(df.nunique())

print("\n8. Sample Records:")
print(df.sample(5))