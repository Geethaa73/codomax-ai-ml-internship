
# Module 01: Introduction to AI & Python
# Program 06: Working with Lists

# Creating a list
subjects = ["Python", "Artificial Intelligence", "Machine Learning"]

print("Subjects:", subjects)

# Accessing list elements
print("\nFirst subject:", subjects[0])

# Adding an element
subjects.append("Deep Learning")
print("\nAfter adding a subject:", subjects)

# Removing an element
subjects.remove("Python")
print("\nAfter removing Python:", subjects)

# Looping through a list
print("\nAll subjects:")
for subject in subjects:
    print(subject)

# Finding the number of elements
print("\nTotal subjects:", len(subjects))
