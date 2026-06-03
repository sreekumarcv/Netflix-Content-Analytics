import pandas as pd
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

csv_path = BASE_DIR / "data" / "processed" / "netflix_cleaned.csv"
db_path = BASE_DIR / "database" / "netflix.db"

df = pd.read_csv(csv_path)

# Split genres
genre_df = df[['show_id', 'title', 'listed_in']].copy()

genre_df['listed_in'] = genre_df['listed_in'].str.split(',')

genre_df = genre_df.explode('listed_in')

genre_df['listed_in'] = genre_df['listed_in'].str.strip()

conn = sqlite3.connect(db_path)

genre_df.to_sql(
    "genres",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Genres table created successfully!")