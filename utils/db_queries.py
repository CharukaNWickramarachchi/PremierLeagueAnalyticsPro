import sqlite3
import pandas as pd

DB_PATH = "data/premier_league.db"


def load_matches():

    conn = sqlite3.connect(DB_PATH)

    df = pd.read_sql(
        "SELECT * FROM matches",
        conn
    )

    conn.close()

    return df