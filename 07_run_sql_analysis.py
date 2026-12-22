
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DB_FILE = BASE_DIR / "data" / "ecommerce_sales.db"
SQL_FILE = BASE_DIR / "sql" / "01_sales_analysis.sql"

conn = sqlite3.connect(DB_FILE)

sql_text = SQL_FILE.read_text(encoding="utf-8")

# Remove SQL comments and split statements
clean_lines = []

for line in sql_text.splitlines():
    if line.strip().startswith("--"):
        continue
    clean_lines.append(line)

clean_sql = "\n".join(clean_lines)

queries = [
    query.strip()
    for query in clean_sql.split(";")
    if query.strip()
]

print("========== SQL BUSINESS ANALYSIS ==========")
print("Total SQL queries found:", len(queries))

for i, query in enumerate(queries, start=1):

    print(f"\n========== QUERY {i} ==========")

    try:
        result = conn.execute(query)

        if result.description:
            columns = [col[0] for col in result.description]
            rows = result.fetchall()

            print(" | ".join(columns))

            for row in rows:
                print(" | ".join(str(value) for value in row))

    except sqlite3.Error as error:
        print("SQL Error:", error)

conn.close()

print("\n========== SQL ANALYSIS COMPLETED ==========")
