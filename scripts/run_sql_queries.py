import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
db_path = BASE_DIR / "database" / "netflix.db"

conn = sqlite3.connect(db_path)
print("SQL SCRIPT STARTED")
queries = {

# KPI 1
"Total Titles": """
SELECT COUNT(*) AS total_titles
FROM netflix;
""",

# KPI 2
"Movies vs TV Shows": """
SELECT type,
       COUNT(*) AS total_titles,
       ROUND(
           COUNT(*) * 100.0 /
           (SELECT COUNT(*) FROM netflix),
           2
       ) AS percentage
FROM netflix
GROUP BY type;
""",

# KPI 3
"Top 15 Countries by Content": """
SELECT country,
       COUNT(*) AS total_titles
FROM netflix
WHERE country <> 'Unknown'
GROUP BY country
ORDER BY total_titles DESC
LIMIT 15;
""",

# KPI 4
"Top Ratings": """
SELECT rating,
       COUNT(*) AS total_titles
FROM netflix
GROUP BY rating
ORDER BY total_titles DESC;
""",

# KPI 5
"Content Growth Trend": """
SELECT release_year,
       COUNT(*) AS total_titles
FROM netflix
GROUP BY release_year
ORDER BY release_year;
""",

# KPI 6
"Most Active Directors": """
SELECT director,
       COUNT(*) AS total_titles
FROM netflix
WHERE director <> 'Unknown'
GROUP BY director
ORDER BY total_titles DESC
LIMIT 15;
""",

# KPI 7
"Content Added to Netflix by Year": """
SELECT
strftime('%Y', date_added) AS year_added,
COUNT(*) AS titles_added
FROM netflix
WHERE date_added IS NOT NULL
GROUP BY year_added
ORDER BY year_added;
""",

# KPI 8
"Top Movie Producing Countries": """
SELECT country,
       COUNT(*) AS movie_count
FROM netflix
WHERE type='Movie'
AND country <> 'Unknown'
GROUP BY country
ORDER BY movie_count DESC
LIMIT 15;
""",

# KPI 9
"Top TV Show Producing Countries": """
SELECT country,
       COUNT(*) AS tv_show_count
FROM netflix
WHERE type='TV Show'
AND country <> 'Unknown'
GROUP BY country
ORDER BY tv_show_count DESC
LIMIT 15;
""",

# KPI 10
"Latest 10 Years Content Trend": """
SELECT release_year,
       COUNT(*) AS titles
FROM netflix
WHERE release_year >= 2012
GROUP BY release_year
ORDER BY release_year;
"""
}

for title, query in queries.items():

    output_folder = BASE_DIR / "outputs" / "reports"

for title, query in queries.items():

    result = pd.read_sql(query, conn)

    file_name = (
        title.lower()
        .replace(" ", "_")
        + ".csv"
    )

    result.to_csv(
        output_folder / file_name,
        index=False
    )

    print(f"Saved: {file_name}")

conn.close()
print("SQL SCRIPT Ended")
