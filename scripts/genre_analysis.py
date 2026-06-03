import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
db_path = BASE_DIR / "database" / "netflix.db"

conn = sqlite3.connect(db_path)

queries = {

"Top 20 Genres": """
SELECT listed_in AS genre,
       COUNT(*) AS total_titles
FROM genres
GROUP BY genre
ORDER BY total_titles DESC
LIMIT 20;
""",

"Movie Genres": """
SELECT g.listed_in AS genre,
       COUNT(*) AS total_titles
FROM genres g
JOIN netflix n
ON g.show_id = n.show_id
WHERE n.type='Movie'
GROUP BY genre
ORDER BY total_titles DESC
LIMIT 15;
""",

"TV Show Genres": """
SELECT g.listed_in AS genre,
       COUNT(*) AS total_titles
FROM genres g
JOIN netflix n
ON g.show_id = n.show_id
WHERE n.type='TV Show'
GROUP BY genre
ORDER BY total_titles DESC
LIMIT 15;
"""
}

for title, query in queries.items():

    result = pd.read_sql(query, conn)

    filename = (
        title.lower()
        .replace(" ", "_")
        + ".csv"
    )

    result.to_csv(
        BASE_DIR / "outputs" / "reports" / filename,
        index=False
    )

    print(f"Saved: {filename}")
conn.close()