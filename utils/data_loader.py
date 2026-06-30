import pandas as pd
from pathlib import Path

MATCH_PATH = Path("data/raw/matches")

def load_match_data():

    dfs = []

    for file in MATCH_PATH.glob("*.csv"):
        df = pd.read_csv(file)
        df["season"] = file.stem
        dfs.append(df)

    return pd.concat(dfs, ignore_index=True)