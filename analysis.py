import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/metadata.csv")

# Inspect first few rows
print(df.head())
print(df.info())
print(df.isnull().sum())

# Clean: drop rows with missing titles/abstracts
df = df.dropna(subset=["title", "abstract"])

# Convert publish_time to datetime
df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")

# --- Analysis ---
# 1. Papers per year
papers_per_year = df["publish_time"].dt.year.value_counts().sort_index()

# 2. Top journals
top_journals = df["journal"].value_counts().head(10)

# 3. Word count in abstracts
df["abstract_word_count"] = df["abstract"].apply(lambda x: len(str(x).split()))

# --- Visualizations ---
plt.figure(figsize=(8,5))
papers_per_year.plot(kind="bar", color="skyblue")
plt.title("Number of Papers Published per Year")
plt.xlabel("Year")
plt.ylabel("Number of Papers")
plt.show()

plt.figure(figsize=(8,5))
top_journals.plot(kind="bar", color="salmon")
plt.title("Top 10 Journals by Publications")
plt.xlabel("Journal")
plt.ylabel("Number of Papers")
plt.show()

sns.histplot(df["abstract_word_count"], bins=50, color="green")
plt.title("Distribution of Abstract Word Counts")
plt.xlabel("Word Count")
plt.ylabel("Frequency")
plt.show()
