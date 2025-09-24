import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load cleaned data
df = pd.read_csv("metadata_cleaned.csv")

st.title("CORD-19 Research Analysis")
st.write("An interactive dashboard of COVID-19 research metadata.")

# Sidebar filters
year_filter = st.sidebar.slider("Select Year", int(df['year'].min()), int(df['year'].max()), (2019, 2022))
df_filtered = df[(df['year'] >= year_filter[0]) & (df['year'] <= year_filter[1])]

# Publications over time
st.subheader("Publications Over Time")
papers_per_year = df_filtered['year'].value_counts().sort_index()
st.bar_chart(papers_per_year)

# Top Journals
st.subheader("Top Journals")
top_journals = df_filtered['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# Word Cloud
st.subheader("Word Cloud of Titles")
all_words = " ".join(df_filtered['title'].astype(str))
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_words)
st.image(wordcloud.to_array())

# Sample data
st.subheader("Sample of the Dataset")
st.dataframe(df_filtered.head(20))
