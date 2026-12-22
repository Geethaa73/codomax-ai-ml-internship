
import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("../datasets/student_scores.csv")

# Separate input and output
X = df[["Hours_Studied"]]
y = df["Exam_Score"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save trained model
joblib.dump(model, "../models/student_score_model.pkl")

print("Machine Learning model saved successfully!")
print("Model location: models/student_score_model.pkl")
