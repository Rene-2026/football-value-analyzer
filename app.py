
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Football Value Analyzer",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Football Value Analyzer")
st.caption("Fodboldanalyse og identifikation af value bets")

# SIDEBAR
st.sidebar.header("Indstillinger")

league = st.sidebar.selectbox(
    "Vælg liga",
    [
        "Premier League",
        "Superligaen",
        "Bundesliga",
        "La Liga",
        "Champions League"
    ]
)

market = st.sidebar.selectbox(
    "Vælg spillemarked",
    [
        "1X2",
        "Over/under mål",
        "Begge hold scorer",
        "Dobbeltchance"
    ]
)

st.header("Analyseoversigt")

col1, col2, col3 = st.columns(3)
col1.metric("Valgt liga", league)
col2.metric("Spillemarked", market)
col3.metric("Modelstatus", "Første analysemodel")

st.divider()

# DATAIMPORT
st.header("📊 Historiske kampdata")

st.write(
    "Upload historiske kampresultater fra en CSV-fil."
)

uploaded_file = st.file_uploader(
    "Vælg CSV-fil",
    type=["csv"]
)

if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        required_columns = [
            "Date", "HomeTeam", "AwayTeam",
            "FTHG", "FTAG", "FTR"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in df.columns
        ]

        if missing_columns:
            st.error(
                f"Følgende kolonner mangler: {missing_columns}"
            )
            st.stop()

        # KLARGØR DATA
        df["FTHG"] = pd.to_numeric(
            df["FTHG"], errors="coerce"
        )

        df["FTAG"] = pd.to_numeric(
            df["FTAG"], errors="coerce"
        )

        df["Date"] = pd.to_datetime(
            df["Date"],
            dayfirst=True,
            errors="coerce"
        )

        df = df.dropna(
            subset=[
                "HomeTeam", "AwayTeam",
                "FTHG", "FTAG"
            ]
        ).copy()

        df["FTHG"] = df["FTHG"].astype(int)
        df["FTAG"] = df["FTAG"].astype(int)

        if df.empty:
            st.error("Der blev ikke fundet gyldige kampe.")
            st.stop()

        st.success("Kampdata er indlæst og kontrolleret!")

        # OVERORDNET STATISTIK
        st.subheader("Dataoversigt")

        total_matches = len(df)
        total_goals = df["FTHG"].sum() + df["FTAG"].sum()
        avg_goals = total_goals / total_matches

        home_wins = (df["FTR"] == "H").sum()
        draws = (df["FTR"] == "D").sum()
        away_wins = (df["FTR"] == "A").sum()

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Antal kampe", total_matches)
        c2.metric("Antal mål", int(total_goals))
        c3.metric("Mål pr. kamp", round(avg_goals, 2))
        c4.metric("Hjemmesejre", int(home_wins))

        st.write(
            f"Uafgjorte: {draws} | "
            f"Udesejre: {away_wins}"
        )

        st.divider()

        # BEREGNING AF HOLDENES STYRKE
        st.header("⚽ Holdenes styrke")

        home_stats = df.groupby("HomeTeam").agg(
            home_matches=("FTHG", "count"),
            home_goals_for=("FTHG", "sum"),
            home_goals_against=("FTAG", "sum")
        )

        away_stats = df.groupby("AwayTeam").agg(
            away_matches=("FTAG", "count"),
            away_goals_for=("FTAG", "sum"),
            away_goals_against=("FTHG", "sum")
        )

        stats = home_stats.join(
            away_stats,
            how="outer"
        ).fillna(0)

        stats["matches"] = (
            stats["home_matches"] +
            stats["away_matches"]
        )

        stats["goals_for"] = (
            stats["home_goals_for"] +
            stats["away_goals_for"]
        )

        stats["goals_against"] = (
            stats["home_goals_against"] +
            stats["away_goals_against"]
        )

        stats["goals_scored_avg"] = (
            stats["goals_for"] /
            stats["matches"]
        )

        stats["goals_conceded_avg"] = (
            stats["goals_against"] /
            stats["matches"]
        )

        # LIGAENS GENNEMSNIT
        league_home_avg = df["FTHG"].mean()
        league_away_avg = df["FTAG"].mean()

        stats["home_attack"] = (
            stats["home_goals_for"] /
            stats["home_matches"].replace(0, pd.NA)
        ) / league_home_avg

        stats["home_defense"] = (
            stats["home_goals_against"] /
            stats["home_matches"].replace(0, pd.NA)
        ) / league_away_avg

        stats["away_attack"] = (
            stats["away_goals_for"] /
            stats["away_matches"].replace(0, pd.NA)
        ) / league_away_avg

        stats["away_defense"] = (
            stats["away_goals_against"] /
            stats["away_matches"].replace(0, pd.NA)
        ) / league_home_avg

        stats = stats.reset_index(
            names="Team"
        )

        stats = stats.sort_values(
            "goals_scored_avg",
            ascending=False
        )

        display_stats = stats[
            [
                "Team",
                "matches",
                "goals_for",
                "goals_against",
                "goals_scored_avg",
                "goals_conceded_avg",
                "home_attack",
                "home_defense",
                "away_attack",
                "away_defense"
            ]
        ].copy()

        display_stats.columns = [
            "Hold",
            "Kampe",
            "Mål scoret",
            "Mål indkasseret",
            "Mål pr. kamp",
            "Indkasserede mål pr. kamp",
            "Hjemmeangreb",
            "Hjemmeforsvar",
            "Udeangreb",
            "Udeforsvar"
        ]

        st.dataframe(
            display_stats.round(2),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Styrkeværdier omkring 1,00 svarer til ligaens "
            "gennemsnit. Over 1,00 er over gennemsnittet. "
            "For forsvar betyder en lav værdi færre "
            "indkasserede mål."
        )

        st.divider()

        # BOOKMAKERODDS
        st.header("💰 Historiske bookmakerodds")

        odds_columns = [
            "AvgH", "AvgD", "AvgA"
        ]

        if all(col in df.columns for col in odds_columns):

            odds_data = df[odds_columns].apply(
                pd.to_numeric,
                errors="coerce"
            )

            st.write(
                "Datasættet indeholder også "
                "gennemsnitlige 1X2-odds."
            )

            st.dataframe(
                odds_data.describe().round(2),
                use_container_width=True
            )

        else:
            st.info(
                "Gennemsnitlige 1X2-odds blev ikke fundet."
            )

        # KAMPDATA
        with st.expander("Vis historiske kampe"):
            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

    except Exception as e:
        st.error(f"Der opstod en fejl: {e}")

else:
    st.info("Upload en CSV-fil for at begynde analysen.")

st.divider()

st.caption(
    "Football Value Analyzer – Analysemodel under udvikling."
)
