
# Module 01: Introduction to AI & Python
# Program 03: Multiplication Table using a For Loop

number = int(input("Enter a number: "))

print("\nMultiplication Table of", number)

for i in range(1, 11):
    print(number, "x", i, "=", number * i)
