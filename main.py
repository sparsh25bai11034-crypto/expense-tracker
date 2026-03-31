
import json
import os

FILE_NAME = "expenses.json"

def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def add_expense():
    amount = float(input("Enter amount: "))
    category = input("Enter category (Food/Travel/Other): ")
    description = input("Enter description: ")

    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    data = load_data()
    data.append(expense)
    save_data(data)

    print("Expense saved successfully!")

def view_expenses():
    data = load_data()
    if not data:
        print("No expenses found.")
        return

    total = 0
    for i, exp in enumerate(data, start=1):
        print(f"{i}. {exp['amount']} - {exp['category']} - {exp['description']}")
        total += exp["amount"]

    print(f"\nTotal Spending: {total}")

def category_summary():
    data = load_data()
    summary = {}

    for exp in data:
        cat = exp["category"]
        summary[cat] = summary.get(cat, 0) + exp["amount"]

    print("\nCategory-wise Spending:")
    for cat, amt in summary.items():
        print(f"{cat}: {amt}")

def main():
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Category Summary")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()