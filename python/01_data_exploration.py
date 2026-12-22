
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset location
file_path = BASE_DIR / "data" / "Online Retail.xlsx"

# Load dataset
df = pd.read_excel(file_path)

print("\n========== DATASET OVERVIEW ==========")

# Display first five records
print("\nFirst 5 records:")
print(df.head())

# Dataset dimensions
print("\nDataset shape:")
print(df.shape)

# Column information
print("\nColumn names:")
print(df.columns.tolist())

# Data types and non-null counts
print("\nDataset information:")
df.info()

# Missing values
print("\nMissing values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Statistical summary
print("\nStatistical summary:")
print(df.describe(include="all"))

print("\n========== EXPLORATION COMPLETED ==========")
