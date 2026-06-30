import pandas as pd


def clean_matches(df):

    df = df.copy()

    df["Date"] = pd.to_datetime(
        df["Date"],
        dayfirst=True,
        errors="coerce"
    )

    df = df.drop_duplicates()

    return df