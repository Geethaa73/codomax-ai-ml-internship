
import pandas as pd

# Load the dataset
df = pd.read_csv("../datasets/student_scores.csv")

# Display the dataset
print("STUDENT SCORE DATASET")
print(df)

# Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Dataset information
print("\nDATASET INFORMATION")
df.info()

# Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Dataset shape
print("\nDATASET SHAPE")
print(df.shape)
