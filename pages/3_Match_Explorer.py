import streamlit as st
import pandas as pd

from utils.db_queries import load_matches

st.set_page_config(
    page_title="Match Explorer",
    page_icon="⚽",
    layout="wide"
)

df = load_matches()

st.title("⚽ Match Explorer")

st.markdown("""
Explore Premier League matches from
2000/01 – 2025/26
""")

# ---------------------------------
# SEASON FILTER
# ---------------------------------

seasons = sorted(
    df["season"].unique()
)

selected_season = st.selectbox(
    "Select Season",
    seasons
)

season_df = df[
    df["season"] == selected_season
]

# ---------------------------------
# MATCH SELECTOR
# ---------------------------------

season_df = season_df.copy()

season_df["Match"] = (
    season_df["HomeTeam"]
    + " vs "
    + season_df["AwayTeam"]
)

selected_match = st.selectbox(
    "Select Match",
    season_df["Match"]
)

match = season_df[
    season_df["Match"] == selected_match
].iloc[0]

# ---------------------------------
# SCORE
# ---------------------------------

st.header(
    f"{match['HomeTeam']} {match['FTHG']} - {match['FTAG']} {match['AwayTeam']}"
)

st.subheader(
    f"Result: {match['FTR']}"
)

# ---------------------------------
# BASIC INFO
# ---------------------------------

c1, c2, c3 = st.columns(3)

c1.metric(
    "Date",
    str(match["Date"])[:10]
)

c2.metric(
    "Referee",
    match["Referee"]
)

c3.metric(
    "Season",
    selected_season
)

st.divider()

# ---------------------------------
# SHOTS
# ---------------------------------

st.subheader("Shots")

c1, c2 = st.columns(2)

c1.metric(
    f"{match['HomeTeam']} Shots",
    int(match["HS"])
)

c2.metric(
    f"{match['AwayTeam']} Shots",
    int(match["AS"])
)

c1, c2 = st.columns(2)

c1.metric(
    f"{match['HomeTeam']} On Target",
    int(match["HST"])
)

c2.metric(
    f"{match['AwayTeam']} On Target",
    int(match["AST"])
)

st.divider()

# ---------------------------------
# CORNERS
# ---------------------------------

st.subheader("Corners")

c1, c2 = st.columns(2)

c1.metric(
    f"{match['HomeTeam']} Corners",
    int(match["HC"])
)

c2.metric(
    f"{match['AwayTeam']} Corners",
    int(match["AC"])
)

st.divider()

# ---------------------------------
# FOULS
# ---------------------------------

st.subheader("Fouls")

c1, c2 = st.columns(2)

c1.metric(
    f"{match['HomeTeam']} Fouls",
    int(match["HF"])
)

c2.metric(
    f"{match['AwayTeam']} Fouls",
    int(match["AF"])
)

st.divider()

# ---------------------------------
# CARDS
# ---------------------------------

st.subheader("Cards")

c1, c2 = st.columns(2)

c1.metric(
    "Home Yellow Cards",
    int(match["HY"])
)

c2.metric(
    "Away Yellow Cards",
    int(match["AY"])
)

c1, c2 = st.columns(2)

c1.metric(
    "Home Red Cards",
    int(match["HR"])
)

c2.metric(
    "Away Red Cards",
    int(match["AR"])
)