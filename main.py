import os
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from dotenv import load_dotenv

load_dotenv(override=True)


filename = os.getenv("CHALLENGE_FILEPATH", "tes.csv")

df = pd.read_csv(
    filename,
    dtype={
        "Title": "string",
        "Language": "category",
        "Source": "category",
        "Description": "string",
    },
    parse_dates=["Date Target", "Date Executed"],
)
df.drop(columns=["Timestamp"], inplace=True)
df = df.sort_values(by=["Date Target"], ascending=False)

st.set_page_config(layout="wide")

with st.container(horizontal=True):
    st.title("Challenges")
    st.space("stretch")
    if st.button("Refresh"):
        st.rerun()

# Other metric before date convertion
long_days = df.iloc[0]["Date Target"] - df.iloc[-1]["Date Target"]
most_frequent_lang = df["Language"].mode()[0]

# convert date to string format
df["Date Target"] = df["Date Target"].dt.strftime("%d-%m-%y")
df["Date Executed"] = df["Date Executed"].dt.strftime("%d-%m-%y")

# metric horizontal
with st.container(horizontal=True):
    st.metric("Total Challenge", len(df))
    st.metric("First Day", df.iloc[-1]["Date Target"])
    st.metric("Last Day", df.iloc[0]["Date Target"])
    st.metric("Days Streaks", pd.Timedelta(long_days).days)
    st.metric(
        "Most Trial", most_frequent_lang, delta=len(df[df["Language"] == "Python"])
    )

# Lang Frequence
lang_data = df["Language"].value_counts()

st.write("### Composition")
col_pie_chart, col_bar_chart = st.columns(2)
with col_pie_chart:
    # labelling and size
    labels = lang_data.index
    sizes = lang_data.values

    # Setup Plot
    fig1, ax1 = plt.subplots()
    ax1.pie(sizes, labels=labels, autopct="%1.1f%%")  # type: ignore
    ax1.axis("equal")
    st.pyplot(fig1)
with col_bar_chart:
    st.bar_chart(lang_data, sort="-count")


# Table
st.title("Table")
st.dataframe(df)

# Source Table
st.title("Source")
source_counts = df["Source"].value_counts().reset_index()
source_counts.columns = ["Source", "Count"]
col_source, _ = st.columns(2)
with col_source:
    st.dataframe(source_counts)
