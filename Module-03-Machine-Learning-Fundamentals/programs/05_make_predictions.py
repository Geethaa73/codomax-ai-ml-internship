
import pandas as pd
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("../datasets/student_scores.csv")

# Separate input and output
X = df[["Hours_Studied"]]
y = df["Exam_Score"]

# Train model using the complete dataset
model = LinearRegression()
model.fit(X, y)

# Get user input
hours = float(input("Enter the number of study hours: "))

# Make prediction
new_data = pd.DataFrame({
    "Hours_Studied": [hours]
})

predicted_score = model.predict(new_data)

# Display result
print("\nSTUDENT SCORE PREDICTION")
print("Study Hours:", hours)
print("Predicted Exam Score:", round(predicted_score[0], 2))
