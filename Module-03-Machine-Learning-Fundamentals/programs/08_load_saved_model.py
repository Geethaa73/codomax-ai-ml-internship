
import joblib
import pandas as pd

# Load saved model
model = joblib.load("../models/student_score_model.pkl")

print("Saved model loaded successfully!")

# Get user input
hours = float(input("\nEnter study hours: "))

# Prepare input data
new_data = pd.DataFrame({
    "Hours_Studied": [hours]
})

# Make prediction
prediction = model.predict(new_data)

print("\nPREDICTION RESULT")
print("Study Hours:", hours)
print("Predicted Exam Score:", round(prediction[0], 2))
