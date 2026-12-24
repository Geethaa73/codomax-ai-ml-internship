
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("=" * 50)
print("TV SHOW POPULARITY ANALYSIS")
print("=" * 50)

# Load cleaned dataset
df = pd.read_csv("datasets/cleaned_tv_shows.csv")

# Remove records without IMDb ratings
rated_shows = df.dropna(subset=["IMDb"]).copy()

# Top 10 highest-rated shows
top_shows = rated_shows.sort_values(
    "IMDb", ascending=False
).head(10)

print("\nTOP 10 HIGHEST-RATED TV SHOWS:")
print(
    top_shows[["Title", "IMDb", "Year"]]
    .to_string(index=False)
)

# IMDb rating distribution
plt.figure(figsize=(9, 5))
sns.histplot(rated_shows["IMDb"], bins=15, kde=True)
plt.title("IMDb Rating Distribution of TV Shows")
plt.xlabel("IMDb Rating")
plt.ylabel("Number of TV Shows")
plt.tight_layout()
plt.savefig("charts/imdb_rating_distribution.png")
plt.show()

# Streaming platform availability
platforms = ["Netflix", "Hulu", "Prime Video", "Disney+"]

platform_counts = df[platforms].sum().sort_values(
    ascending=False
)

print("\nSTREAMING PLATFORM AVAILABILITY:")
print(platform_counts)

plt.figure(figsize=(9, 5))
sns.barplot(x=platform_counts.index, y=platform_counts.values)
plt.title("TV Show Availability by Streaming Platform")
plt.xlabel("Streaming Platform")
plt.ylabel("Number of TV Shows")
plt.tight_layout()
plt.savefig("charts/platform_popularity_comparison.png")
plt.show()

# Average IMDb rating by platform
average_ratings = {}

for platform in platforms:
    available = df[df[platform] == 1]
    average_ratings[platform] = available["IMDb"].mean()

print("\nAVERAGE IMDb RATINGS BY PLATFORM:")
print(pd.Series(average_ratings).round(2))

print("\nPopularity analysis completed!")
print("Charts saved inside charts folder.")
