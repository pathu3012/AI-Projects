
expenses = []

def add_expense():
    name = input("Enter expense name: ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    if amount <= 0:
        print("Enter a valid amount!")
        return

    expense = {
        "name": name,
        "category": category,
        "amount": amount
    }

    expenses.append(expense)
    print("Expense added successfully!")

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n===== EXPENSE HISTORY =====")

    for expense in expenses:
        print(
            expense["name"],
            "|", expense["category"],
            "| Rs.", expense["amount"]
        )

def total_expenses():
    total = sum(item["amount"] for item in expenses)
    print("Total Expenses: Rs.", total)

def highest_expense():
    if not expenses:
        print("No expenses recorded.")
        return

    highest = max(expenses, key=lambda x: x["amount"])
    print("Highest Expense:", highest["name"])
    print("Amount: Rs.", highest["amount"])

def category_summary():
    summary = {}

    for expense in expenses:
        category = expense["category"]
        summary[category] = (
            summary.get(category, 0) + expense["amount"]
        )

    print("\n===== CATEGORY SUMMARY =====")

    for category, amount in summary.items():
        print(category, ": Rs.", amount)

def budget_status():
    budget = float(input("Enter your monthly budget: "))
    total = sum(item["amount"] for item in expenses)

    print("Budget: Rs.", budget)
    print("Spent: Rs.", total)
    print("Remaining: Rs.", budget - total)

while True:
    print("\n===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Highest Expense")
    print("5. Category Summary")
    print("6. Budget Status")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        highest_expense()
    elif choice == "5":
        category_summary()
    elif choice == "6":
        budget_status()
    elif choice == "7":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice!")
