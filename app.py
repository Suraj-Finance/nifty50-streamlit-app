
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Nifty 50 Stock List",
    page_icon="📈",
    layout="wide"
)

st.title("📈 Nifty 50 Stock List")
st.write("Simple Streamlit web app to display and filter Nifty 50 stocks.")

st.info(
    "Disclaimer: This app is for educational and informational purposes only. "
    "It does not provide financial advice, investment recommendations, or buy/sell signals."
)

@st.cache_data
def load_data():
    return pd.read_csv("nifty50.csv")

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")
search_text = st.sidebar.text_input("Search company or symbol")

sector_options = sorted(df["Sector"].dropna().unique())
selected_sectors = st.sidebar.multiselect(
    "Sector",
    options=sector_options,
    default=sector_options
)

filtered_df = df[df["Sector"].isin(selected_sectors)].copy()

if search_text:
    search_text_lower = search_text.lower()
    filtered_df = filtered_df[
        filtered_df["Company"].str.lower().str.contains(search_text_lower, na=False)
        | filtered_df["Symbol"].str.lower().str.contains(search_text_lower, na=False)
    ]

# KPI row
col1, col2, col3 = st.columns(3)
col1.metric("Stocks displayed", len(filtered_df))
col2.metric("Total stocks in file", len(df))
col3.metric("Sectors selected", len(selected_sectors))

st.subheader("Nifty 50 Table")
st.dataframe(filtered_df, use_container_width=True, hide_index=True)

st.subheader("Sector Count")
sector_count = filtered_df.groupby("Sector").size().reset_index(name="Count").sort_values("Count", ascending=False)
st.bar_chart(sector_count, x="Sector", y="Count")

st.caption("Tip: Replace nifty50.csv anytime if you want to refresh the stock list from the official NSE constituent file.")
