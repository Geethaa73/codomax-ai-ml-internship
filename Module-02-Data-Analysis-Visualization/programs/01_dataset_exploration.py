
import pandas as pd

# Load the dataset
df = pd.read_csv("../datasets/student_performance.csv")

# Display the complete dataset
print("\nSTUDENT PERFORMANCE DATASET")
print(df)

# Display the first five rows
print("\nFIRST FIVE ROWS")
print(df.head())

# Display dataset information
print("\nDATASET INFORMATION")
df.info()

# Display statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Display column names
print("\nCOLUMN NAMES")
print(df.columns)

# Display number of rows and columns
print("\nDATASET SHAPE")
print(df.shape)
