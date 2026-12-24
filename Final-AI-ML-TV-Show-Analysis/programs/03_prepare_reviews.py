
import zipfile
import ijson
import pandas as pd
import re

print("=" * 50)
print("TV SHOW REVIEW DATA PREPARATION")
print("=" * 50)

# Load TV show dataset
shows = pd.read_csv("datasets/cleaned_tv_shows.csv")

def normalize_title(title):
    return re.sub(r"[^a-z0-9]", "", str(title).lower())

# Create title and year lookup
show_lookup = {}

for _, row in shows.iterrows():
    title = normalize_title(row["Title"])
    year = str(row["Year"]).strip()

    if year.isdigit():
        show_lookup[(title, year)] = row["Title"]

matched_reviews = []

zip_path = "/Users/geetha/Downloads/archive.zip"

with zipfile.ZipFile(zip_path, "r") as archive:
    with archive.open("sample.json") as file:

        for review in ijson.items(file, "item"):

            movie_title = review.get("movie", "")

            # Extract the year from parentheses
            year_match = re.search(r"\((\d{4})", movie_title)

            if not year_match:
                continue

            review_year = year_match.group(1)

            # Remove year information from title
            clean_title = re.sub(
                r"\s*\(\d{4}.*?\)\s*$",
                "",
                movie_title
            ).strip()

            normalized = normalize_title(clean_title)

            key = (normalized, review_year)

            if key not in show_lookup:
                continue

            rating = review.get("rating")

            if rating is None:
                continue

            try:
                rating = float(rating)
            except (ValueError, TypeError):
                continue

            matched_reviews.append({
                "Title": show_lookup[key],
                "Year": review_year,
                "Rating": rating,
                "Review_Summary": review.get("review_summary", ""),
                "Review_Detail": review.get("review_detail", ""),
                "Review_Date": review.get("review_date", "")
            })

            if len(matched_reviews) >= 10000:
                break

# Save matched reviews
reviews_df = pd.DataFrame(matched_reviews)

reviews_df.to_csv(
    "datasets/tv_show_reviews.csv",
    index=False
)

print("\nReview preparation completed!")
print("Total matched reviews:", len(reviews_df))

print("\nFirst 10 matched reviews:")
print(reviews_df.head(10).to_string(index=False))

print("\nReviews per TV show:")
print(reviews_df["Title"].value_counts().head(10))

print("\nSaved: datasets/tv_show_reviews.csv")
