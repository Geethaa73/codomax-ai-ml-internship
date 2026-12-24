
import joblib

print("=" * 50)
print("TV SHOW SENTIMENT PREDICTION")
print("=" * 50)

# Load trained model
model = joblib.load("models/sentiment_model.pkl")

# Test reviews
reviews = [
    "This TV show is amazing and I really enjoyed watching it.",
    "The story was boring and the acting was terrible.",
    "The show was okay, nothing special."
]

# Predict sentiment
predictions = model.predict(reviews)

for review, sentiment in zip(reviews, predictions):
    print("\nReview:", review)
    print("Predicted Sentiment:", sentiment)

print("\nSentiment testing completed!")
