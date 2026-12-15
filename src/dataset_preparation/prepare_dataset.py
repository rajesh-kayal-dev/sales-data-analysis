
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import MinMaxScaler, OneHotEncoder
from sklearn.model_selection import train_test_split


# 1. Load dataset
df = pd.read_csv(
    "data/processed/sales.csv",
    dtype={"InvoiceNo": str, "StockCode": str}
)


# 2. Select relevant features
dataset = df[
    ["Quantity", "UnitPrice", "Country", "InvoiceDate", "Revenue"]
].copy()


# 3. Feature engineering
dataset["InvoiceDate"] = pd.to_datetime(dataset["InvoiceDate"])

dataset["Year"] = dataset["InvoiceDate"].dt.year
dataset["Month"] = dataset["InvoiceDate"].dt.month
dataset["Day"] = dataset["InvoiceDate"].dt.day
dataset["Hour"] = dataset["InvoiceDate"].dt.hour

dataset.drop(columns=["InvoiceDate"])


# 4. Separate features and target
X = dataset.drop(columns=["Revenue"])
y = dataset["Revenue"]


# 5. Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# 6. Define preprocessing
numeric_columns = [
    "Quantity", "UnitPrice", "Year", "Month", "Day", "Hour"
]

categorical_columns = ["Country"]

preprocessor = ColumnTransformer(
    transformers=[
        ("numeric", MinMaxScaler(), numeric_columns),
        (
            "categorical",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_columns
        )
    ]
)


# 7. Apply preprocessing
X_train = preprocessor.fit_transform(X_train)
X_test = preprocessor.transform(X_test)


# 8. Validate final dataset
print("\n--- FINAL DATASET ---")
print("Training features:", X_train.shape)
print("Testing features:", X_test.shape)
print("Training target:", y_train.shape)
print("Testing target:", y_test.shape)
