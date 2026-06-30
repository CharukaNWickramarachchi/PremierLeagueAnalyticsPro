from utils.data_loader import load_match_data
import pandas as pd
import os

os.makedirs(
    "data/processed",
    exist_ok=True
)

matches = load_match_data()

matches["Date"] = pd.to_datetime(
    matches["Date"],
    dayfirst=True,
    errors="coerce"
)

matches = matches.drop_duplicates()

matches.to_csv(
    "data/processed/matches_clean.csv",
    index=False
)

print(matches.shape)