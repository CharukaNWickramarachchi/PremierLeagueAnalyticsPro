import sqlite3
import pandas as pd


def create_database():

    conn = sqlite3.connect(
        "data/premier_league.db"
    )

    matches = pd.read_csv(
        "data/processed/matches_clean.csv"
    )

    matches.to_sql(
        "matches",
        conn,
        if_exists="replace",
        index=False
    )

    conn.close()

    print("Database Created Successfully")