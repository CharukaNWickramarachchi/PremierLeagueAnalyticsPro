import sqlite3
import pandas as pd

conn = sqlite3.connect(
    "data/premier_league.db"
)

query = """
SELECT *
FROM matches
LIMIT 5
"""

df = pd.read_sql(
    query,
    conn
)

print(df)

conn.close()