import json

# Load JSON file
with open("documents/json/sample.json", "r") as file:
    data = json.load(file)

# Display complete data
print("--- JSON DATA ---")
print(data)

# Access specific values
print("\nCustomer:", data["name"])
print("Country:", data["country"])

# Access nested data
print("\n--- ORDERS ---")

for order in data["orders"]:
    print(
        order["product"],
        order["quantity"],
        order["price"]
    )

