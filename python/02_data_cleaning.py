
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
INPUT_FILE = BASE_DIR / "data" / "Online Retail.xlsx"
OUTPUT_FILE = BASE_DIR / "data" / "cleaned_online_retail.csv"

# Load dataset
df = pd.read_excel(INPUT_FILE)

print("========== DATA CLEANING ==========")

# 1. Check duplicate records
print("\nDuplicate records before cleaning:", df.duplicated().sum())

# 2. Remove exact duplicate rows
df = df.drop_duplicates()

print("Duplicate records after cleaning:", df.duplicated().sum())

# 3. Standardise text columns
df["Description"] = df["Description"].str.strip()
df["Country"] = df["Country"].str.strip()

# 4. Identify missing descriptions
print("\nMissing descriptions:", df["Description"].isnull().sum())

# 5. Identify missing customer IDs
print("Missing Customer IDs:", df["CustomerID"].isnull().sum())

# 6. Create a cancellation indicator
df["IsCancellation"] = df["InvoiceNo"].astype(str).str.startswith("C")

# 7. Calculate transaction value
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# 8. Save cleaned dataset
df.to_csv(OUTPUT_FILE, index=False)

print("\nFinal dataset shape:", df.shape)
print("Total revenue including returns/cancellations:", df["Revenue"].sum())
print("\nCleaned dataset saved to:", OUTPUT_FILE)

print("\n========== CLEANING COMPLETED ==========")
