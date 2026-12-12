import csv
import os
from datetime import date

FILE_NAME = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]


def create_file():
    """Create the CSV file with a header if it does not exist."""
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def add_expense():
    category = input("Category (e.g., Food, Travel, Study): ").strip()
    description = input("Description: ").strip()

    try:
        amount = float(input("Amount: ₹").strip())
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number for the amount.")
        return

    expense = {
        "date": date.today().isoformat(),
        "category": category or "Other",
        "description": description or "No description",
        "amount": f"{amount:.2f}",
    }

    create_file()
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow(expense)

    print("Expense saved successfully!")


def read_expenses():
    create_file()
    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def view_expenses():
    expenses = read_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\nDATE        CATEGORY      DESCRIPTION                 AMOUNT")
    print("-" * 68)
    for item in expenses:
        print(
            f"{item['date']:<11} "
            f"{item['category'][:12]:<14} "
            f"{item['description'][:26]:<28} "
            f"₹{float(item['amount']):.2f}"
        )


def show_total():
    expenses = read_expenses()
    total = sum(float(item["amount"]) for item in expenses)
    print(f"Total expenses: ₹{total:.2f}")


def show_category_totals():
    expenses = read_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    for item in expenses:
        category = item["category"]
        totals[category] = totals.get(category, 0) + float(item["amount"])

    print("\nSpending by category:")
    for category, total in sorted(totals.items()):
        print(f"{category}: ₹{total:.2f}")


def main():
    create_file()
    while True:
        print("\n=== PERSONAL EXPENSE TRACKER ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show total spending")
        print("4. Show spending by category")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            show_category_totals()
        elif choice == "5":
            print("Thank you for using the Expense Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
