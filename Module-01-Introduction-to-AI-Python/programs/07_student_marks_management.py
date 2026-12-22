
# Module 01: Introduction to AI & Python
# Mini Project: Student Marks Management System

def calculate_average(marks):
    return sum(marks) / len(marks)

def find_result(average):
    if average >= 90:
        return "Excellent"
    elif average >= 75:
        return "Very Good"
    elif average >= 50:
        return "Pass"
    else:
        return "Fail"


name = input("Enter student name: ")

marks = []

for i in range(1, 4):
    mark = float(input(f"Enter subject {i} marks: "))
    marks.append(mark)

average = calculate_average(marks)
result = find_result(average)

print("\n----- Student Report -----")
print("Student Name:", name)
print("Marks:", marks)
print("Total Marks:", sum(marks))
print("Average:", round(average, 2))
print("Result:", result)
