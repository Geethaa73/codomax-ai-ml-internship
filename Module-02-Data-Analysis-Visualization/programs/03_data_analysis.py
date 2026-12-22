
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("../datasets/cleaned_student_performance.csv")

print("STUDENT PERFORMANCE ANALYSIS")

# Calculate average marks
average_marks = np.mean(df["Marks"])
print("\nAverage Marks:", round(average_marks, 2))

# Find highest and lowest marks
print("Highest Marks:", np.max(df["Marks"]))
print("Lowest Marks:", np.min(df["Marks"]))

# Calculate median
print("Median Marks:", np.median(df["Marks"]))

# Calculate standard deviation
print("Standard Deviation:", round(np.std(df["Marks"]), 2))

# Find students who scored above 80
print("\nSTUDENTS WHO SCORED ABOVE 80")
print(df[df["Marks"] > 80][["Name", "Marks"]])

# Find students with attendance above 90
print("\nSTUDENTS WITH ATTENDANCE ABOVE 90%")
print(df[df["Attendance"] > 90][["Name", "Attendance"]])

# Calculate average marks by subject
print("\nSUBJECT-WISE AVERAGE MARKS")
print(df.groupby("Subject")["Marks"].mean())

# Count students in each grade
print("\nGRADE DISTRIBUTION")
print(df["Grade"].value_counts())

print("\nDATA ANALYSIS COMPLETED!")
