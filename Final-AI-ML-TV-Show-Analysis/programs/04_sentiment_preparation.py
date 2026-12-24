
import pandas as pd

print("=" * 50)
print("TV SHOW SENTIMENT PREPARATION")
print("=" * 50)

# Load matched reviews
df = pd.read_csv("datasets/tv_show_reviews.csv")

# Remove empty review text
df["Review_Detail"] = df["Review_Detail"].fillna("")
df["Review_Summary"] = df["Review_Summary"].fillna("")

df["Review_Text"] = (
    df["Review_Summary"] + " " + df["Review_Detail"]
).str.strip()

df = df[df["Review_Text"].str.len() > 0].copy()

# Assign sentiment labels using ratings
def assign_sentiment(rating):
    if rating <= 4:
        return "Negative"
    elif rating <= 6:
        return "Neutral"
    else:
        return "Positive"

df["Sentiment"] = df["Rating"].apply(assign_sentiment)

# Save prepared dataset
df.to_csv(
    "datasets/prepared_tv_show_reviews.csv",
    index=False
)

print("\nSentiment preparation completed!")

print("\nSentiment Distribution:")
print(df["Sentiment"].value_counts())

print("\nPrepared Dataset Shape:", df.shape)

print("\nSample Prepared Reviews:")
print(df[["Title", "Rating", "Sentiment"]].head(10))

print("\nSaved: datasets/prepared_tv_show_reviews.csv")
