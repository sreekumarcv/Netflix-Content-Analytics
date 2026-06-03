import pandas as pd
import sqlite3
from pathlib import Path

print("Script Started")

BASE_DIR = Path(__file__).resolve().parent.parent
print("Base Dir:", BASE_DIR)

csv_path = BASE_DIR / "data" / "processed" / "netflix_cleaned.csv"
db_path = BASE_DIR / "database" / "netflix.db"

print("CSV Exists:", csv_path.exists())
print("DB Path:", db_path)

df = pd.read_csv(csv_path)

conn = sqlite3.connect(db_path)

df.to_sql(
    "netflix",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Database Created Successfully")