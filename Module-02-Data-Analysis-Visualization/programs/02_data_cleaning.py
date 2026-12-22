
import pandas as pd

# Load the dataset
df = pd.read_csv("../datasets/student_performance.csv")

print("ORIGINAL DATASET")
print(df)

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].mean()
)

# Remove invalid marks
df = df[(df["Marks"] >= 0) & (df["Marks"] <= 100)]

# Remove invalid attendance
df = df[
    (df["Attendance"] >= 0) &
    (df["Attendance"] <= 100)
]

# Save cleaned dataset
df.to_csv("../datasets/cleaned_student_performance.csv", index=False)

print("\nCLEANED DATASET")
print(df)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")
