
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("../datasets/cleaned_student_performance.csv")

# -----------------------------
# 1. BAR CHART
# -----------------------------

plt.figure(figsize=(10, 5))

plt.bar(df["Name"], df["Marks"], color="skyblue")

plt.title("Student Marks Comparison")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("../charts/student_marks_bar_chart.png")
plt.show()


# -----------------------------
# 2. LINE CHART
# -----------------------------

plt.figure(figsize=(10, 5))

plt.plot(
    df["Name"],
    df["Marks"],
    marker="o",
    color="green",
    linewidth=2
)

plt.title("Student Performance Trend")
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("../charts/student_performance_line_chart.png")
plt.show()


# -----------------------------
# 3. PIE CHART
# -----------------------------

grade_counts = df["Grade"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    grade_counts,
    labels=grade_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Grade Distribution")

plt.savefig("../charts/student_grade_pie_chart.png")
plt.show()

print("All three charts created successfully!")
