import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Clean dataset load cheyyam
df = pd.read_csv('imdb_clean.csv')

# ── 1. Histogram ──────────────────────────────
plt.figure(figsize=(10, 5))
sns.histplot(df['Rating'], bins=20, color='steelblue')
plt.title('Movie Rating Distribution')
plt.xlabel('Rating')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('histogram.png')
plt.show()

# ── 2. Box Plot ───────────────────────────────
plt.figure(figsize=(8, 5))
sns.boxplot(x=df['Rating'], color='lightgreen')
plt.title('Rating Box Plot')
plt.xlabel('Rating')
plt.tight_layout()
plt.savefig('boxplot.png')
plt.show()

# ── 3. Top Genres Bar Chart ───────────────────
plt.figure(figsize=(10, 5))
genre_counts = df['Genre'].str.split(',').explode().str.strip().value_counts().head(10)
sns.barplot(x=genre_counts.values, y=genre_counts.index, palette='viridis')
plt.title('Top 10 Genres')
plt.xlabel('Number of Movies')
plt.ylabel('Genre')
plt.tight_layout()
plt.savefig('genres.png')
plt.show()

# ── 4. Movies by Year Count Plot ─────────────
plt.figure(figsize=(15, 5))
df['Year'] = df['Year'].astype(int)
year_counts = df['Year'].value_counts().sort_index()
sns.barplot(x=year_counts.index, y=year_counts.values, palette='coolwarm')
plt.title('Movies Released Per Year')
plt.xlabel('Year')
plt.ylabel('Count')
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig('movies_per_year.png')
plt.show()

# ── 5. Correlation Heatmap ────────────────────
plt.figure(figsize=(8, 6))
cols = ['Rating', 'Votes', 'Meta_score', 'Year']
corr = df[cols].dropna().corr()
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('heatmap.png')
plt.show()

print("All graphs saved!")