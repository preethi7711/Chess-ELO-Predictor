import streamlit as st
import matplotlib.pyplot as plt
from features import (
    extract_features_from_pgn,
    extract_features_from_pgn_text
)
from predict import predict_elo

st.set_page_config(page_title="Chess ELO Predictor", layout="wide")

st.title("♟️ AI Chess ELO Predictor")

# Player selection
player_color = st.selectbox(
    "Select Player to Analyze",
    ["White", "Black"]
)

# Input method
st.subheader("📥 Input Method")
input_mode = st.radio(
    "Choose input type:",
    ["Upload PGN File", "Paste PGN Text"]
)

features = None

# File input
if input_mode == "Upload PGN File":
    uploaded_file = st.file_uploader("Upload PGN file", type=["pgn"])

    if uploaded_file:
        with open("temp.pgn", "wb") as f:
            f.write(uploaded_file.read())

        features = extract_features_from_pgn("temp.pgn", player_color)

# Text input
elif input_mode == "Paste PGN Text":
    pgn_text = st.text_area("Paste your PGN here")

    if pgn_text:
        features = extract_features_from_pgn_text(pgn_text, player_color)

# Output
if features:
    avg_len, win_rate, cpl, blunders = features
    elo = predict_elo(features)

    st.divider()

    st.subheader(f"📊 Analysis for {player_color}")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("ELO", int(elo))
    col2.metric("Win Rate", f"{win_rate:.2f}")
    col3.metric("Avg CPL", int(cpl))
    col4.metric("Blunders", blunders)

    st.divider()

    # Chart
    st.subheader("📈 Performance Overview")

    fig, ax = plt.subplots()
    ax.bar(
        ["Game Length", "Win Rate (%)", "CPL", "Blunders"],
        [avg_len, win_rate * 100, cpl, blunders]
    )
    st.pyplot(fig)

    st.divider()

    # Insights
    st.subheader("🧠 AI Insights")

    if cpl > 120:
        st.warning("High centipawn loss → Improve move accuracy")

    if blunders > 5:
        st.error("Too many blunders → Focus on tactics")

    if win_rate > 0.65:
        st.success("Strong performance!")

    if win_rate < 0.4:
        st.warning("Low win rate → Improve openings & strategy")

    if cpl < 50 and blunders < 2:
        st.success("Excellent precision play!")