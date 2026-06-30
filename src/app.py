from pathlib import Path

import pandas as pd
import streamlit as st


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sample_synthetic_data.csv"

st.set_page_config(page_title="Pet Care Data Tracker", layout="wide")
st.title("Pet Care Data Tracker")
st.caption("Optional personal analytics project with synthetic data.")

df = pd.read_csv(DATA_PATH, parse_dates=["date"])
c1, c2, c3 = st.columns(3)
c1.metric("Completion rate", f"{df['completed'].mean() * 100:.1f}%")
c2.metric("Total expenses", f"${df['cost_usd'].sum():.2f}")
c3.metric("Tracked days", df["date"].nunique())

st.subheader("Activity mix")
st.bar_chart(df["category"].value_counts())

st.subheader("Expenses over time")
expenses = df.groupby("date")["cost_usd"].sum()
st.line_chart(expenses)

st.subheader("Tracker table")
st.dataframe(df.sort_values("date", ascending=False), use_container_width=True)
