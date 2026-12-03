
import streamlit as st

st.set_page_config(
    page_title="Football Value Analyzer",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Football Value Analyzer")

st.markdown(
    "### Fodboldanalyse og identifikation af value bets"
)

st.info(
    "Velkommen! Vi er ved at bygge vores analyseplatform. "
    "De første funktioner bliver udviklet her."
)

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

st.subheader("Analyseoversigt")

col1, col2, col3 = st.columns(3)

col1.metric("Valgt liga", league)
col2.metric("Spillemarked", market)
col3.metric("Modelstatus", "Under opbygning")

st.divider()

st.subheader("Næste funktioner")

st.write("1. Indlæsning af historiske kampresultater")
st.write("2. Beregning af holdenes styrke")
st.write("3. Beregning af kampenes sandsynligheder")
st.write("4. Sammenligning med Oddset-odds")
st.write("5. Identifikation af value bets")
