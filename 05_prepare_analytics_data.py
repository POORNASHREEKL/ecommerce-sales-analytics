
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "cleaned_online_retail.csv"
OUTPUT_FILE = BASE_DIR / "data" / "analytics_ready.csv"

df = pd.read_csv(INPUT_FILE)

print("========== PREPARING ANALYTICS DATA ==========")

# Identify transaction types
df["IsCancellation"] = (
    df["InvoiceNo"].astype(str).str.startswith("C")
)

df["IsReturn"] = df["Quantity"] < 0

df["IsBadDebtAdjustment"] = (
    df["Description"].fillna("").str.contains(
        "adjust bad debt", case=False
    )
)

df["IsZeroPrice"] = df["UnitPrice"] == 0

df["IsMissingCustomer"] = df["CustomerID"].isna()

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Flag records suitable for standard product-sales analysis
df["IsStandardSale"] = (
    (~df["IsCancellation"]) &
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0) &
    (~df["IsBadDebtAdjustment"])
)

# Save all records with classification flags
df.to_csv(OUTPUT_FILE, index=False)

# Summary
print("\nTransaction classification:")
print("Total records:", len(df))
print("Standard sale records:", df["IsStandardSale"].sum())
print("Cancellation records:", df["IsCancellation"].sum())
print("Return/negative quantity records:", df["IsReturn"].sum())
print("Bad debt adjustments:", df["IsBadDebtAdjustment"].sum())
print("Zero price records:", df["IsZeroPrice"].sum())

print("\nStandard sales revenue:")
print(
    df.loc[df["IsStandardSale"], "Revenue"].sum()
)

print("\nAnalytics-ready dataset saved to:")
print(OUTPUT_FILE)

print("\n========== COMPLETED ==========")
