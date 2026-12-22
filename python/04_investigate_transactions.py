
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "cleaned_online_retail.csv"

df = pd.read_csv(INPUT_FILE)

print("========== TRANSACTION INVESTIGATION ==========")

# 1. Negative quantity without a cancellation invoice
negative_non_cancel = df[
    (df["Quantity"] < 0) &
    (~df["IsCancellation"].astype(str).str.lower().eq("true"))
]

print("\nNegative quantities without cancellation invoices:")
print(len(negative_non_cancel))

print(negative_non_cancel[
    ["InvoiceNo", "StockCode", "Description",
     "Quantity", "UnitPrice", "CustomerID"]
].head(10).to_string(index=False))

# 2. Cancellation invoices with positive quantities
cancel_positive = df[
    (df["IsCancellation"].astype(str).str.lower() == "true") &
    (df["Quantity"] > 0)
]

print("\nCancellation invoices with positive quantities:")
print(len(cancel_positive))

# 3. Negative unit prices
negative_prices = df[df["UnitPrice"] < 0]

print("\nNegative unit price records:")
print(len(negative_prices))

print(negative_prices[
    ["InvoiceNo", "StockCode", "Description",
     "Quantity", "UnitPrice", "Revenue"]
].head(10).to_string(index=False))

# 4. Zero unit prices
zero_prices = df[df["UnitPrice"] == 0]

print("\nZero unit price records:", len(zero_prices))

print(zero_prices[
    ["InvoiceNo", "StockCode", "Description",
     "Quantity", "UnitPrice"]
].head(10).to_string(index=False))

# 5. Very large quantities
large_quantity = df[df["Quantity"].abs() > 1000]

print("\nRecords with absolute quantity above 1000:")
print(len(large_quantity))

print("\n========== INVESTIGATION COMPLETED ==========")
