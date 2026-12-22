
import pandas as pd
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("../datasets/student_scores.csv")

# Input feature (X)
X = df[["Hours_Studied"]]

# Target variable (y)
y = df["Exam_Score"]

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Display results
print("TRAINING AND TESTING DATA SPLIT")

print("\nTraining input data:")
print(X_train)

print("\nTesting input data:")
print(X_test)

print("\nTraining dataset size:", len(X_train))
print("Testing dataset size:", len(X_test))

print("\nData splitting completed successfully!")
