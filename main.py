import os
import streamlit as st
import pandas as pd

from dotenv import load_dotenv

load_dotenv(override=True)


filename = os.getenv("FILEPATH", "tes.csv")

df = pd.read_csv(filename)
df.drop(columns=["Timestamp"], inplace=True)

st.set_page_config(layout="wide")

st.title("Challenges")


if st.button("Refresh"):
    st.rerun()

st.metric("Total Challenge", len(df))
st.dataframe(df)
