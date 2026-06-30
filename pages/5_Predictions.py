import streamlit as st
import pandas as pd

from utils.db_queries import load_matches
from utils.ml import train_model

st.set_page_config(
    page_title="Match Prediction",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Match Outcome Prediction")

st.markdown("""
Predict match outcomes using Machine Learning.

Premier League Seasons 2000/01 – 2025/26
""")

df = load_matches()

model, le_home, le_away, accuracy = train_model(df)

teams = sorted(
    df["HomeTeam"].unique()
)

home_team = st.selectbox(
    "Home Team",
    teams
)

away_team = st.selectbox(
    "Away Team",
    teams,
    index=1
)

st.info(
    f"Model Accuracy: {accuracy:.2%}"
)

if st.button("Predict Match"):

    home_encoded = le_home.transform(
        [home_team]
    )[0]

    away_encoded = le_away.transform(
        [away_team]
    )[0]

    prediction = model.predict_proba(
        [
            [
                home_encoded,
                away_encoded
            ]
        ]
    )[0]

    classes = model.classes_

    probs = dict(
        zip(
            classes,
            prediction
        )
    )

    home_prob = probs.get("H", 0) * 100
    draw_prob = probs.get("D", 0) * 100
    away_prob = probs.get("A", 0) * 100

    st.subheader("Prediction")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Home Win %",
        round(home_prob, 1)
    )

    c2.metric(
        "Draw %",
        round(draw_prob, 1)
    )

    c3.metric(
        "Away Win %",
        round(away_prob, 1)
    )

    if home_prob > draw_prob and home_prob > away_prob:
        st.success(
            f"Predicted Winner: {home_team}"
        )

    elif away_prob > home_prob and away_prob > draw_prob:
        st.success(
            f"Predicted Winner: {away_team}"
        )

    else:
        st.warning(
            "Predicted Result: Draw"
        )