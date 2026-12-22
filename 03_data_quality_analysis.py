
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "cleaned_online_retail.csv"

df = pd.read_csv(INPUT_FILE)

print("========== DATA QUALITY ANALYSIS ==========")

# 1. Cancellation analysis
print("\nCancellation records:")
print(df["IsCancellation"].value_counts())

# 2. Negative quantity analysis
negative_quantity = df[df["Quantity"] < 0]
print("\nNegative quantity records:", len(negative_quantity))

# 3. Zero or negative prices
invalid_prices = df[df["UnitPrice"] <= 0]
print("Zero or negative unit prices:", len(invalid_prices))

# 4. Missing customer IDs
print("Missing Customer IDs:", df["CustomerID"].isnull().sum())

# 5. Revenue analysis
print("\nRevenue by cancellation status:")
print(df.groupby("IsCancellation")["Revenue"].sum())

# 6. Quantity analysis
print("\nQuantity statistics:")
print(df["Quantity"].describe())

# 7. Unit price analysis
print("\nUnit price statistics:")
print(df["UnitPrice"].describe())

print("\n========== ANALYSIS COMPLETED ==========")
