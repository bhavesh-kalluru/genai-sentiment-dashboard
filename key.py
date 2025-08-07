import streamlit as st

def main():
    st.title("GenAI Sentiment Dashboard")

    # … your other UI …

    # First Analyze button
    if st.button("Analyze", key="analyze_submit"):
        run_analysis()

    # Maybe you have a second Analyze button elsewhere—
    # give it a different key
    if st.button("Analyze", key="analyze_side"):
        run_analysis()

def run_analysis():
    st.write("Running sentiment analysis…")
    # … your analysis code …

if __name__ == "__main__":
    main()
