import streamlit as st
import pandas as pd
import plotly.express as px

from utils.db_queries import load_matches

st.set_page_config(
    page_title="Home Dashboard",
    page_icon="⚽",
    layout="wide"
)

df = load_matches()

# -----------------------------
# TITLE
# -----------------------------

st.title("⚽ Premier League Analytics Pro")

st.markdown("""
### Data Coverage

Premier League Seasons **2000/01 – 2025/26**
""")

# -----------------------------
# KPI SECTION
# -----------------------------

total_matches = len(df)

total_goals = (
    df["FTHG"].sum()
    + df["FTAG"].sum()
)

avg_goals = round(
    total_goals / total_matches,
    2
)

home_win_pct = round(
    (df["FTR"] == "H").mean() * 100,
    1
)

away_win_pct = round(
    (df["FTR"] == "A").mean() * 100,
    1
)

draw_pct = round(
    (df["FTR"] == "D").mean() * 100,
    1
)

c1, c2, c3, c4, c5, c6 = st.columns(6)

c1.metric("Matches", f"{total_matches:,}")
c2.metric("Goals", f"{total_goals:,}")
c3.metric("Avg Goals", avg_goals)
c4.metric("Home Win %", home_win_pct)
c5.metric("Away Win %", away_win_pct)
c6.metric("Draw %", draw_pct)

st.divider()

# -----------------------------
# GOALS BY SEASON
# -----------------------------

season_goals = (
    df.groupby("season")[["FTHG", "FTAG"]]
    .sum()
)

season_goals["Goals"] = (
    season_goals["FTHG"]
    + season_goals["FTAG"]
)

fig1 = px.bar(
    season_goals,
    x=season_goals.index,
    y="Goals",
    title="Goals Scored Per Season"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# -----------------------------
# RESULTS DISTRIBUTION
# -----------------------------

results = pd.DataFrame(
    {
        "Result": [
            "Home Win",
            "Away Win",
            "Draw"
        ],
        "Count": [
            (df["FTR"] == "H").sum(),
            (df["FTR"] == "A").sum(),
            (df["FTR"] == "D").sum()
        ]
    }
)

fig2 = px.pie(
    results,
    values="Count",
    names="Result",
    title="Match Result Distribution"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# -----------------------------
# TOP WINNING TEAMS
# -----------------------------

home_wins = (
    df[df["FTR"] == "H"]
    .groupby("HomeTeam")
    .size()
)

away_wins = (
    df[df["FTR"] == "A"]
    .groupby("AwayTeam")
    .size()
)

wins = (
    home_wins.add(
        away_wins,
        fill_value=0
    )
)

wins = (
    wins.sort_values(
        ascending=False
    )
    .head(10)
)

fig3 = px.bar(
    x=wins.values,
    y=wins.index,
    orientation="h",
    title="Top 10 Teams by Wins"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# -----------------------------
# TOP SCORING TEAMS
# -----------------------------

home_goals = (
    df.groupby("HomeTeam")["FTHG"]
    .sum()
)

away_goals = (
    df.groupby("AwayTeam")["FTAG"]
    .sum()
)

goals = (
    home_goals.add(
        away_goals,
        fill_value=0
    )
)

goals = (
    goals.sort_values(
        ascending=False
    )
    .head(10)
)

fig4 = px.bar(
    x=goals.values,
    y=goals.index,
    orientation="h",
    title="Top 10 Teams by Goals"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# -----------------------------
# RECENT MATCHES
# -----------------------------

st.subheader("Recent Matches")

recent = (
    df.sort_values(
        "Date",
        ascending=False
    )
    .head(20)
)

st.dataframe(
    recent[
        [
            "Date",
            "HomeTeam",
            "AwayTeam",
            "FTHG",
            "FTAG",
            "FTR"
        ]
    ],
    use_container_width=True
)