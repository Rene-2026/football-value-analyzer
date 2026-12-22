
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Football Value Analyzer",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Football Value Analyzer")
st.caption("Fodboldanalyse og identifikation af value bets")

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
col3.metric("Modelstatus", "Under opbygning")

st.divider()

st.header("📊 Historiske kampdata")

st.write(
    "Upload en CSV-fil med historiske fodboldkampe. "
    "Vi begynder med at kontrollere og vise dataene."
)

uploaded_file = st.file_uploader(
    "Vælg CSV-fil",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        st.success("CSV-filen er indlæst!")

        st.subheader("Dataoversigt")

        col1, col2 = st.columns(2)
        col1.metric("Antal kampe", len(df))
        col2.metric("Antal kolonner", len(df.columns))

        st.subheader("Indhold")
        st.dataframe(df, use_container_width=True)

        st.subheader("Kolonnenavne")
        st.write(list(df.columns))

    except Exception as e:
        st.error(f"Kunne ikke læse filen: {e}")

else:
    st.info("Upload en CSV-fil for at begynde analysen.")

st.divider()

st.header("Næste funktioner")

st.write("1. Import af historiske kampresultater")
st.write("2. Beregning af holdenes styrke")
st.write("3. Sandsynlighedsberegning")
st.write("4. Value-beregning")
st.write("5. Evaluering af modellens resultater")
