
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("=" * 50)
print("TV SHOW DATA ANALYSIS")
print("=" * 50)

# Load cleaned dataset
df = pd.read_csv("datasets/cleaned_tv_shows.csv")

# 1. Streaming platform analysis
platforms = ["Netflix", "Hulu", "Prime Video", "Disney+"]

platform_counts = df[platforms].sum().sort_values(ascending=False)

print("\nTV SHOWS AVAILABLE ON EACH PLATFORM:")
print(platform_counts)

plt.figure(figsize=(9, 5))
sns.barplot(x=platform_counts.index, y=platform_counts.values)
plt.title("TV Shows Available on Streaming Platforms")
plt.xlabel("Streaming Platform")
plt.ylabel("Number of TV Shows")
plt.tight_layout()
plt.savefig("charts/platform_analysis.png")
plt.show()

# 2. Top 10 IMDb-rated TV shows
top_shows = (
    df.dropna(subset=["IMDb"])
    .sort_values("IMDb", ascending=False)
    .head(10)
)

print("\nTOP 10 HIGHEST-RATED TV SHOWS:")
print(top_shows[["Title", "IMDb", "Year"]].to_string(index=False))

plt.figure(figsize=(10, 6))
sns.barplot(data=top_shows, x="IMDb", y="Title")
plt.title("Top 10 TV Shows by IMDb Rating")
plt.xlabel("IMDb Rating")
plt.ylabel("TV Show")
plt.tight_layout()
plt.savefig("charts/top_rated_shows.png")
plt.show()

# 3. Release year analysis
year_counts = df["Year"].value_counts().sort_index()

print("\nTV SHOW RELEASES BY YEAR:")
print(year_counts.tail(10))

plt.figure(figsize=(12, 5))
year_counts.plot(kind="line", marker="o")
plt.title("TV Show Releases Over the Years")
plt.xlabel("Release Year")
plt.ylabel("Number of TV Shows")
plt.tight_layout()
plt.savefig("charts/releases_by_year.png")
plt.show()

print("\nEDA COMPLETED SUCCESSFULLY!")
print("Charts saved inside the charts folder.")
