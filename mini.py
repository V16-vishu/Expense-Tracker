import json
from datetime import datetime

# File to store expense data
FILE_NAME = "expenses.json"

# ---------------- File Handling ----------------
def load_expenses():
    """Load expenses from file if exists, else return empty list."""
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_expenses(expenses):
    """Save expenses to file in JSON format."""
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

# ---------------- Expense Functions ----------------
def add_expense(expenses):
    """Add a new expense to the list."""
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount! Try again.")
        return
    
    category = input("Enter category (Food, Transport, Entertainment, etc.): ").capitalize()
    
    # Auto-date (user can also enter custom date)
    date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ")
    if date_input.strip() == "":
        date = datetime.now().strftime("%Y-%m-%d")
    else:
        date = date_input

    # Add expense record
    expense = {"amount": amount, "category": category, "date": date}
    expenses.append(expense)
    save_expenses(expenses)
    print("✅ Expense added successfully!")

def view_summary(expenses):
    """View summaries of expenses."""
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    print("\n--- Expense Summary ---")
    total = sum(exp["amount"] for exp in expenses)
    print(f"Total overall spending: ${total:.2f}")

    # Spending by category
    category_summary = {}
    for exp in expenses:
        category_summary[exp["category"]] = category_summary.get(exp["category"], 0) + exp["amount"]
    
    print("\nSpending by Category:")
    for cat, amt in category_summary.items():
        print(f"{cat}: ${amt:.2f}")
    
    # Spending by date
    date_summary = {}
    for exp in expenses:
        date_summary[exp["date"]] = date_summary.get(exp["date"], 0) + exp["amount"]

    print("\nSpending by Date:")
    for date, amt in date_summary.items():
        print(f"{date}: ${amt:.2f}")

def list_expenses(expenses):
    """List all expenses with IDs for editing/deleting."""
    if not expenses:
        print("No expenses to display.")
        return False
    
    print("\n--- All Expenses ---")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. {exp['date']} | {exp['category']} | ${exp['amount']:.2f}")
    return True

def delete_expense(expenses):
    """Delete an expense by its index."""
    if not list_expenses(expenses):
        return
    
    try:
        idx = int(input("Enter the expense number to delete: ")) - 1
        if 0 <= idx < len(expenses):
            removed = expenses.pop(idx)
            save_expenses(expenses)
            print(f"🗑 Deleted expense: {removed['category']} - ${removed['amount']:.2f} on {removed['date']}")
        else:
            print("Invalid expense number.")
    except ValueError:
        print("Invalid input!")

def edit_expense(expenses):
    """Edit an existing expense."""
    if not list_expenses(expenses):
        return
    
    try:
        idx = int(input("Enter the expense number to edit: ")) - 1
        if 0 <= idx < len(expenses):
            exp = expenses[idx]
            print(f"Editing: {exp['category']} - ${exp['amount']:.2f} on {exp['date']}")

            # Update fields (press Enter to skip)
            new_amount = input(f"Enter new amount (current: {exp['amount']}): ")
            if new_amount.strip():
                exp['amount'] = float(new_amount)

            new_category = input(f"Enter new category (current: {exp['category']}): ")
            if new_category.strip():
                exp['category'] = new_category.capitalize()

            new_date = input(f"Enter new date (YYYY-MM-DD) (current: {exp['date']}): ")
            if new_date.strip():
                exp['date'] = new_date

            save_expenses(expenses)
            print("✏ Expense updated successfully!")
        else:
            print("Invalid expense number.")
    except ValueError:
        print("Invalid input!")

# ---------------- Menu ----------------
def menu():
    expenses = load_expenses()

    while True:
        print("\n===== Personal Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. View All Expenses")
        print("4. Edit Expense")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_summary(expenses)
        elif choice == "3":
            list_expenses(expenses)
        elif choice == "4":
            edit_expense(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Exiting... Have a great day!")
            break
        else:
            print("Invalid choice! Try again.")

# ---------------- Run Program ----------------
if __name__ == "__main__":
    menu()