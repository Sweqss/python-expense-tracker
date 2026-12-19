import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


def load_expenses():
    """Load expenses from the JSON file, or return an empty list if none exists."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        print("Warning: Could not read data file. Starting fresh.")
        return []


def save_expenses(expenses):
    """Save the list of expenses to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    """Prompt the user for expense details and add it to the list."""
    print("\n--- Add New Expense ---")
    try:
        amount = float(input("Amount (e.g., 12.50): ").strip())
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Category (e.g., Food, Rent, Transport): ").strip().title()
    if not category:
        category = "General"

    description = input("Short description (optional): ").strip()
    date_str = datetime.now().strftime("%Y-%m-%d")

    expense = {
        "date": date_str,
        "category": category,
        "amount": round(amount, 2),
        "description": description,
    }

    expenses.append(expense)
    save_expenses(expenses)
    print(f"Saved: {amount:.2f} under '{category}' on {date_str}.")


def view_expenses(expenses):
    """Display all recorded expenses in a clean table format."""
    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'Date':<12} {'Category':<15} {'Amount':>10}  {'Description'}")
    print("-" * 55)
    for item in expenses:
        print(
            f"{item['date']:<12} {item['category']:<15} "
            f"{item['amount']:>10.2f}  {item['description']}"
        )


def show_summary(expenses):
    """Calculate and display total spending and totals per category."""
    print("\n--- Spending Summary ---")
    if not expenses:
        print("No expenses to summarize.")
        return

    total = sum(item["amount"] for item in expenses)
    by_category = {}

    for item in expenses:
        cat = item["category"]
        by_category[cat] = by_category.get(cat, 0) + item["amount"]

    for cat, cat_total in sorted(by_category.items(), key=lambda x: x[1], reverse=True):
        percentage = (cat_total / total) * 100
        print(f"{cat:<15}: {cat_total:>8.2f} ({percentage:.1f}%)")

    print("-" * 35)
    print(f"{'Total Spent':<15}: {total:>8.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add an expense")
        print("2. View all expenses")
        print("3. View spending summary")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
