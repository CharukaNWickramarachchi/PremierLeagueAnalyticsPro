import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder


def train_model(df):

    model_df = df.copy()

    le_home = LabelEncoder()
    le_away = LabelEncoder()

    model_df["HomeEncoded"] = le_home.fit_transform(
        model_df["HomeTeam"]
    )

    model_df["AwayEncoded"] = le_away.fit_transform(
        model_df["AwayTeam"]
    )

    X = model_df[
        [
            "HomeEncoded",
            "AwayEncoded"
        ]
    ]

    y = model_df["FTR"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42
    )

    model.fit(
        X_train,
        y_train
    )

    accuracy = model.score(
        X_test,
        y_test
    )

    return (
        model,
        le_home,
        le_away,
        accuracy
    )