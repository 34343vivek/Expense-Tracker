# Expense Tracker
# Author: Vivek Bhagora
# Description: A simple Python program to track daily expenses.

import csv

FILENAME = "expenses.csv"

def add_expense(date, category, amount, description):
    """Add an expense entry and save it to a CSV file."""
    with open(FILENAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])
    print("✅ Expense added successfully!")


def view_expenses():
    """View all expenses from the CSV file."""
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            print("\n=== All Expenses ===")
            for row in reader:
                print(f"Date: {row[0]}, Category: {row[1]}, Amount: ₹{row[2]}, Description: {row[3]}")
    except FileNotFoundError:
        print("⚠️ No expenses recorded yet.")


def total_expenses():
    """Calculate the total amount spent."""
    total = 0
    try:
        with open(FILENAME, mode="r") as file:
            reader = csv.reader(file)
            for row in reader:
                total += float(row[2])
        print(f"\n💰 Total Expenses: ₹{total}")
    except FileNotFoundError:
        print("⚠️ No expenses recorded yet.")


def main():
    print("=== Expense Tracker ===")
    while True:
        print("\n1️⃣ Add Expense")
        print("2️⃣ View Expenses")
        print("3️⃣ Total Expenses")
        print("4️⃣ Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            date = input("Enter date (YYYY-MM-DD): ")
            category = input("Enter category (Food, Travel, etc.): ")
            amount = input("Enter amount: ")
            description = input("Enter description: ")
            add_expense(date, category, amount, description)

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expenses()

        elif choice == "4":
            print("👋 Exiting Expense Tracker. Goodbye!")
            break

        else:
            print("❌ Invalid option. Please try again.")


if __name__ == "__main__":
    main()
