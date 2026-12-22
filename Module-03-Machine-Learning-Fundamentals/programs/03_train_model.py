
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("../datasets/student_scores.csv")

# Separate input and output
X = df[["Hours_Studied"]]
y = df["Exam_Score"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create Linear Regression model
model = LinearRegression()

# Train the model
model.fit(X_train, y_train)

# Display model details
print("MACHINE LEARNING MODEL TRAINING")

print("\nModel trained successfully!")

print("\nModel Coefficient:")
print(model.coef_)

print("\nModel Intercept:")
print(model.intercept_)

# Predict test data
predictions = model.predict(X_test)

print("\nACTUAL VS PREDICTED SCORES")

for actual, predicted in zip(y_test, predictions):
    print(
        f"Actual Score: {actual}, "
        f"Predicted Score: {predicted:.2f}"
    )
