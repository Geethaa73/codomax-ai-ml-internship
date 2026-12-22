
# ==========================================
# PERSONAL EXPENSE TRACKER
# Internship: Codomax AI & ML
# ==========================================

import csv
import os

FILE_NAME = "expenses.csv"

# Load expenses from CSV file
def load_expenses():
    expenses = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                expenses.append(row)

    return expenses


# Save expenses to CSV file
def save_expenses(expenses):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["date", "category", "description", "amount"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(expenses)


# Add a new expense
def add_expense(expenses):
    print("\n--- Add New Expense ---")

    date = input("Enter date (DD-MM-YYYY): ")
    category = input("Enter category: ").strip().title()
    description = input("Enter description: ")

    try:
        amount = float(input("Enter amount (₹): "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid amount.")
        return

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense added and saved successfully!")


# View all expenses
def view_expenses(expenses):
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    for index, expense in enumerate(expenses, start=1):
        print(f"\nExpense {index}")
        print("Date:", expense["date"])
        print("Category:", expense["category"])
        print("Description:", expense["description"])
        print("Amount: ₹", expense["amount"])


# Calculate total expenses
def total_expenses(expenses):
    total = sum(expense["amount"] for expense in expenses)

    print("\n--- Total Expenses ---")
    print(f"Total Amount: ₹{total:.2f}")


# Category-wise expense report
def category_report(expenses):
    print("\n--- Category-wise Expense Report ---")

    if not expenses:
        print("No expenses available.")
        return

    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    for category, total in category_totals.items():
        print(f"{category}: ₹{total:.2f}")


# Main menu
def main():
    expenses = load_expenses()

    print("\nWelcome to Personal Expense Tracker!")

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Calculate Total Expenses")
        print("4. Category-wise Expense Report")
        print("5. Exit")
        print("=====================================")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            total_expenses(expenses)

        elif choice == "4":
            category_report(expenses)

        elif choice == "5":
            print("\nThank you for using Expense Tracker!")
            print("Your expenses are saved successfully.")
            break

        else:
            print("\nInvalid choice. Please select between 1 and 5.")


# Run the application
if __name__ == "__main__":
    main()
