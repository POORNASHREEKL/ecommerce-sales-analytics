
import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

CSV_FILE = BASE_DIR / "data" / "analytics_ready.csv"
DB_FILE = BASE_DIR / "data" / "ecommerce_sales.db"

print("========== LOADING SQLITE DATABASE ==========")

df = pd.read_csv(CSV_FILE)

conn = sqlite3.connect(DB_FILE)

df.to_sql(
    "sales",
    conn,
    if_exists="replace",
    index=False
)

# Verify database
result = pd.read_sql_query(
    "SELECT COUNT(*) AS total_records FROM sales",
    conn
)

print("\nDatabase verification:")
print(result)

# Preview table
preview = pd.read_sql_query(
    "SELECT * FROM sales LIMIT 5",
    conn
)

print("\nFirst five records:")
print(preview)

conn.close()

print("\nDatabase saved to:", DB_FILE)
print("\n========== DATABASE LOADING COMPLETED ==========")
