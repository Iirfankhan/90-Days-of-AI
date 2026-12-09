"""Expense tracker: stores expenses in a CSV file so they survive between runs."""
import csv
import os

FILE = "expenses.csv"


def load_expenses():
    """Return a list of expenses read from the CSV file."""
    expenses = []
    if os.path.exists(FILE):
        with open(FILE, newline="") as f:
            for row in csv.DictReader(f):
                expenses.append({"item": row["item"], "amount": float(row["amount"])})
    return expenses


def save_expenses(expenses):
    """Write all expenses to the CSV file."""
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["item", "amount"])
        writer.writeheader()
        writer.writerows(expenses)


def main():
    expenses = load_expenses()

    while True:
        print("\n1. Add expense")
        print("2. List expenses")
        print("3. Show total")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            item = input("Item: ").strip().title()
            if not item:
                print("Item cannot be empty.")
                continue
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Please enter a number.")
                continue
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            expenses.append({"item": item, "amount": amount})
            print(f"Added {item}: {amount:.2f}")

        elif choice == "2":
            if not expenses:
                print("No expenses yet.")
            else:
                for number, expense in enumerate(expenses, start=1):
                    print(f"{number}. {expense['item']}: {expense['amount']:.2f}")

        elif choice == "3":
            total = sum(expense["amount"] for expense in expenses)
            print(f"Total: {total:.2f}")

        elif choice == "4":
            save_expenses(expenses)
            print("Saved. Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()