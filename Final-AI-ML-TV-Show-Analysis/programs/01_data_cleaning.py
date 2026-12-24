
import pandas as pd

print("=" * 50)
print("TV SHOW DATA CLEANING")
print("=" * 50)

# Load original dataset
df = pd.read_csv("datasets/TV_Shows.csv")

print("\nOriginal Dataset Shape:", df.shape)

# Remove unnecessary columns
df.drop(columns=["Unnamed: 0", "type"], inplace=True)

# Convert Rotten Tomatoes percentage to numeric
df["Rotten Tomatoes"] = (
    df["Rotten Tomatoes"]
    .str.replace("%", "", regex=False)
)

df["Rotten Tomatoes"] = pd.to_numeric(
    df["Rotten Tomatoes"], errors="coerce"
)

# Fill missing Age values
df["Age"] = df["Age"].fillna("Unknown")

# Remove duplicate records if any
df.drop_duplicates(subset=["Title", "Year"], inplace=True)

# Save cleaned dataset
df.to_csv("datasets/cleaned_tv_shows.csv", index=False)

print("\nData cleaning completed!")

print("\nCleaned Dataset Shape:", df.shape)

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nFirst 5 Cleaned Records:")
print(df.head())

print("\nCleaned dataset saved successfully!")
