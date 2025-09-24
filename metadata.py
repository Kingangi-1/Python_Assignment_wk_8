import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud


# Load the dataset
df = pd.read_csv("metadata.csv")

# Check shape
print("Number of rows:", df.shape[0])
print("Number of columns:", df.shape[1])


# Display first 5 rows
print(df.head())

# Check column names
print(df.columns)

# Check data types and missing values
print(df.info())


# Check missing values
print(df.isnull().sum())

# Unique journals
print("Unique journals:", df['journal'].nunique())

# Sample list of journals
print(df['journal'].dropna().unique()[:10])

# Publication date range

df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Now you can safely check earliest and latest
print("Earliest date:", df['publish_time'].min())
print("Latest date:", df['publish_time'].max())

# Part 2

# Check missing values
missing = df.isnull().sum().sort_values(ascending=False)
print(missing.head(10))

# Example: Drop columns with too many missing values
df_cleaned = df.drop(columns=['license', 'sha'], errors='ignore')

# Fill missing titles/abstracts with placeholder
df_cleaned['title'] = df_cleaned['title'].fillna("No Title")
df_cleaned['abstract'] = df_cleaned['abstract'].fillna("No Abstract")
# After cleaning
# Convert publish_time to datetime

df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['year'] = df['publish_time'].dt.year

# Save cleaned dataset
df.to_csv("metadata_cleaned.csv", index=False)
print("Saved metadata_cleaned.csv with 'year' column")






# Convert publish_time to datetime
df_cleaned['publish_time'] = pd.to_datetime(df_cleaned['publish_time'], errors='coerce')

# Extract year
df_cleaned['year'] = df_cleaned['publish_time'].dt.year

# Add abstract word count
df_cleaned['abstract_word_count'] = df_cleaned['abstract'].apply(lambda x: len(str(x).split()))


#Part 3 Visualization 

# Count papers by year
papers_per_year = df_cleaned['year'].value_counts().sort_index()

# Top journals
top_journals = df_cleaned['journal'].value_counts().head(10)

# Most frequent words in titles
from collections import Counter
import re

def clean_text(text):
    return re.sub(r'[^a-zA-Z ]', '', str(text).lower()).split()

all_words = []
df_cleaned['title'].dropna().apply(lambda x: all_words.extend(clean_text(x)))
word_freq = Counter(all_words).most_common(20)


# 1. Publications over time
papers_per_year.plot(kind='bar', figsize=(10,5))
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

# 2. Top journals
top_journals.plot(kind='barh', figsize=(10,5))
plt.title("Top Journals Publishing COVID-19 Research")
plt.xlabel("Number of Papers")
plt.show()

# 3. Word cloud of titles
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(" ".join(all_words))
plt.figure(figsize=(10,6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis("off")
plt.show()

# 4. Papers by source
df_cleaned['source_x'].value_counts().head(10).plot(kind='bar', figsize=(10,5))
plt.title("Distribution of Paper Counts by Source")
plt.ylabel("Number of Papers")
plt.show()






