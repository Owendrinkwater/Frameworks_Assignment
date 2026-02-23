import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

# -----------------------------------
# PAGE TITLE
# -----------------------------------
st.title("CORD-19 Data Explorer")
st.write("Interactive exploration of COVID-19 research papers")

# -----------------------------------
# LOAD DATA
# -----------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("metadata_sample.csv")
    
    # Convert publish_time
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df = df.dropna(subset=["publish_time"])
    df["year"] = df["publish_time"].dt.year
    
    # Handle missing values
    df["abstract"] = df["abstract"].fillna("")
    df["authors"] = df["authors"].fillna("Unknown")
    df["journal"] = df["journal"].fillna("Unknown")
    
    return df

df = load_data()

# -----------------------------------
# SIDEBAR FILTERS
# -----------------------------------
st.sidebar.header("Filters")

min_year = int(df["year"].min())
max_year = int(df["year"].max())

year_range = st.sidebar.slider(
    "Select Year Range",
    min_year,
    max_year,
    (min_year, max_year)
)

selected_journal = st.sidebar.selectbox(
    "Select Journal",
    ["All"] + sorted(df["journal"].unique())
)

# Apply filters
filtered_df = df[
    (df["year"] >= year_range[0]) &
    (df["year"] <= year_range[1])
]

if selected_journal != "All":
    filtered_df = filtered_df[filtered_df["journal"] == selected_journal]

# -----------------------------------
# PUBLICATIONS OVER TIME
# -----------------------------------
st.subheader("Publications Over Time")

papers_per_year = filtered_df["year"].value_counts().sort_index()

fig1, ax1 = plt.subplots()
ax1.plot(papers_per_year.index, papers_per_year.values, marker="o")
ax1.set_xlabel("Year")
ax1.set_ylabel("Number of Papers")
ax1.set_title("Publications Over Time")

st.pyplot(fig1)

# -----------------------------------
# TOP JOURNALS
# -----------------------------------
st.subheader("Top Publishing Journals")

top_journals = filtered_df["journal"].value_counts().head(10)

fig2, ax2 = plt.subplots()
top_journals.plot(kind="bar", ax=ax2)
ax2.set_xlabel("Journal")
ax2.set_ylabel("Number of Papers")
ax2.set_title("Top 10 Journals")

st.pyplot(fig2)

# -----------------------------------
# SAMPLE DATA
# -----------------------------------
st.subheader("Sample Data")

st.dataframe(filtered_df.head(20))