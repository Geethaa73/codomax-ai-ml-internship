
# Module 01: Introduction to AI & Python
# Program 04: Number Guessing Game using While Loop

secret_number = 7

print("Welcome to the Number Guessing Game!")

guess = 0

while guess != secret_number:
    guess = int(input("Guess the number (1-10): "))

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("Congratulations! You guessed it correctly!")
