import streamlit as st
import pandas as pd
import plotly.express as px

from utils.db_queries import load_matches

st.set_page_config(
    page_title="League Insights",
    page_icon="📈",
    layout="wide"
)

df = load_matches()

st.title("📈 League Insights")

st.markdown("""
Premier League Seasons **2000/01 – 2025/26**

Data-driven insights and exploratory analysis.
""")

# =====================================
# TOP SCORING TEAMS
# =====================================

home_goals = df.groupby("HomeTeam")["FTHG"].sum()
away_goals = df.groupby("AwayTeam")["FTAG"].sum()

total_goals = (
    home_goals.add(
        away_goals,
        fill_value=0
    )
    .sort_values(ascending=False)
    .head(10)
)

fig1 = px.bar(
    x=total_goals.values,
    y=total_goals.index,
    orientation="h",
    title="Top 10 Highest Scoring Teams"
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# =====================================
# TOP WINNING TEAMS
# =====================================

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
    .sort_values(ascending=False)
    .head(10)
)

fig2 = px.bar(
    x=wins.values,
    y=wins.index,
    orientation="h",
    title="Top 10 Winning Teams"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# =====================================
# HOME ADVANTAGE
# =====================================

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

advantage = pd.DataFrame({
    "Result": [
        "Home Win",
        "Away Win",
        "Draw"
    ],
    "Percentage": [
        home_win_pct,
        away_win_pct,
        draw_pct
    ]
})

fig3 = px.pie(
    advantage,
    values="Percentage",
    names="Result",
    title="Home Advantage Analysis"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# =====================================
# GOALS BY SEASON
# =====================================

season_goals = (
    df.groupby("season")[["FTHG", "FTAG"]]
    .sum()
)

season_goals["Goals"] = (
    season_goals["FTHG"]
    + season_goals["FTAG"]
)

fig4 = px.line(
    season_goals,
    x=season_goals.index,
    y="Goals",
    markers=True,
    title="Goals Scored Per Season"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# =====================================
# MOST AGGRESSIVE TEAMS
# =====================================

home_cards = (
    df.groupby("HomeTeam")["HY"]
    .sum()
)

away_cards = (
    df.groupby("AwayTeam")["AY"]
    .sum()
)

cards = (
    home_cards.add(
        away_cards,
        fill_value=0
    )
    .sort_values(ascending=False)
    .head(10)
)

fig5 = px.bar(
    x=cards.values,
    y=cards.index,
    orientation="h",
    title="Most Aggressive Teams (Yellow Cards)"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

# =====================================
# SHOTS VS GOALS
# =====================================

df["TotalShots"] = (
    df["HS"]
    + df["AS"]
)

df["TotalGoals"] = (
    df["FTHG"]
    + df["FTAG"]
)

fig6 = px.scatter(
    df,
    x="TotalShots",
    y="TotalGoals",
    title="Relationship Between Shots and Goals",
    opacity=0.6
)

st.plotly_chart(
    fig6,
    use_container_width=True
)

# =====================================
# CORRELATION
# =====================================

corr_cols = [
    "HS",
    "AS",
    "HST",
    "AST",
    "HF",
    "AF",
    "HC",
    "AC",
    "HY",
    "AY",
    "FTHG",
    "FTAG"
]

corr = df[corr_cols].corr()

st.subheader("Correlation Matrix")

st.dataframe(
    corr.round(2),
    use_container_width=True
)