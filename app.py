import streamlit as st
import pandas as pd

# Example sentiment analysis function
def analyze_sentiment(text):
    # Replace this stub with your real model/logic
    return "Positive" if "good" in text.lower() else "Negative"

st.title("GenAI Sentiment Dashboard")

# Text input area (one entry per line)
user_input = st.text_area(
    "Enter text to analyze (one entry per line):",
    height=200,
    placeholder="Type or paste your sentences here..."
)

if st.button("Analyze", key="analyze_input"):
    if user_input.strip():
        # Split into non-empty lines
        lines = [line.strip() for line in user_input.split("\n") if line.strip()]
        # Analyze each line
        results = [{"Text": line, "Sentiment": analyze_sentiment(line)} for line in lines]
        df = pd.DataFrame(results)
        st.write("### Analysis Results", df, use_container_width=True)
    else:
        st.warning("⚠️ Please enter some text before clicking Analyze!")
