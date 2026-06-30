import streamlit as st
import pandas as pd
import plotly.express as px

from utils.db_queries import load_matches

st.set_page_config(
    page_title="Team Analytics",
    page_icon="📊",
    layout="wide"
)

df = load_matches()

st.title("📊 Team Analytics")

st.markdown("""
Analyze team performance across Premier League seasons
(2000/01 – 2025/26)
""")

# ----------------------------
# TEAM SELECTOR
# ----------------------------

teams = sorted(
    set(df["HomeTeam"]).union(
        set(df["AwayTeam"])
    )
)

selected_team = st.selectbox(
    "Select Team",
    teams
)

# ----------------------------
# TEAM MATCHES
# ----------------------------

team_matches = df[
    (df["HomeTeam"] == selected_team)
    |
    (df["AwayTeam"] == selected_team)
]

# ----------------------------
# CALCULATE STATS
# ----------------------------

wins = 0
draws = 0
losses = 0

goals_scored = 0
goals_conceded = 0

for _, row in team_matches.iterrows():

    if row["HomeTeam"] == selected_team:

        goals_scored += row["FTHG"]
        goals_conceded += row["FTAG"]

        if row["FTR"] == "H":
            wins += 1
        elif row["FTR"] == "D":
            draws += 1
        else:
            losses += 1

    else:

        goals_scored += row["FTAG"]
        goals_conceded += row["FTHG"]

        if row["FTR"] == "A":
            wins += 1
        elif row["FTR"] == "D":
            draws += 1
        else:
            losses += 1

# ----------------------------
# KPI CARDS
# ----------------------------

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Matches", len(team_matches))
c2.metric("Wins", wins)
c3.metric("Draws", draws)
c4.metric("Losses", losses)
c5.metric("Win %", round(wins / len(team_matches) * 100, 1))

c1, c2 = st.columns(2)

c1.metric("Goals Scored", goals_scored)
c2.metric("Goals Conceded", goals_conceded)

st.divider()

# ----------------------------
# HOME VS AWAY
# ----------------------------

home_matches = team_matches[
    team_matches["HomeTeam"] == selected_team
]

away_matches = team_matches[
    team_matches["AwayTeam"] == selected_team
]

home_wins = (
    home_matches["FTR"] == "H"
).sum()

away_wins = (
    away_matches["FTR"] == "A"
).sum()

home_away = pd.DataFrame(
    {
        "Location": [
            "Home",
            "Away"
        ],
        "Wins": [
            home_wins,
            away_wins
        ]
    }
)

fig = px.bar(
    home_away,
    x="Location",
    y="Wins",
    title=f"{selected_team} Home vs Away Wins"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ----------------------------
# GOALS BY SEASON
# ----------------------------

season_stats = []

for season in sorted(
    team_matches["season"].unique()
):

    season_df = team_matches[
        team_matches["season"] == season
    ]

    goals = 0

    for _, row in season_df.iterrows():

        if row["HomeTeam"] == selected_team:
            goals += row["FTHG"]
        else:
            goals += row["FTAG"]

    season_stats.append(
        [season, goals]
    )

season_df = pd.DataFrame(
    season_stats,
    columns=[
        "Season",
        "Goals"
    ]
)

fig2 = px.line(
    season_df,
    x="Season",
    y="Goals",
    markers=True,
    title=f"{selected_team} Goals by Season"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# ----------------------------
# RECENT MATCHES
# ----------------------------

st.subheader(
    f"Recent Matches - {selected_team}"
)

recent = (
    team_matches
    .sort_values(
        "Date",
        ascending=False
    )
    .head(15)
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