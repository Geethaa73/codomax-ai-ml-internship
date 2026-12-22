
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("../datasets/student_scores.csv")

# Separate input and output
X = df[["Hours_Studied"]]
y = df["Exam_Score"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Generate predictions
predictions = model.predict(X)

# Create visualization
plt.scatter(X, y, color="blue", label="Actual Scores")
plt.plot(X, predictions, color="red", label="Prediction Line")

plt.title("Student Score Prediction")
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.legend()
plt.grid(True)

# Save chart
plt.savefig("../charts/student_score_prediction.png")

plt.show()

print("Visualization created successfully!")
