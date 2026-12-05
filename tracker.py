import json
import os
from datetime import datetime

FILENAME = "expenses.json"

def load_expenses():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILENAME, "w") as file:
        json.dump(expenses, file, indent=4)

def add_expense(expenses):
    try:
        amount = float(input("Enter amount (₹): "))
        category = input("Enter category (Food, Travel, Shopping, etc.): ")
        description = input("Enter description: ")
        
        # Smart Feature 1: Automatic current date aur time capture karna
        current_date = datetime.now().strftime("%d-%m-%Y %H:%M")
        
        expense = {
            "amount": amount,
            "category": category,
            "description": description,
            "date": current_date
        }
        expenses.append(expense)
        save_expenses(expenses)
        print("✅ Expense added successfully with date!\n")
    except ValueError:
        print("❌ Invalid amount! Please enter a valid number.\n")

def view_expenses(expenses):
    if not expenses:
        print("📂 No expenses recorded yet.\n")
        return
    print("\n--- Your Expenses ---")
    total = 0
    for i, exp in enumerate(expenses, 1):
        date = exp.get('date', 'Unknown Date')
        print(f"{i}. ₹{exp['amount']} | {exp['category']} | {exp['description']} | 📅 {date}")
        total += exp['amount']
    print(f"💰 Total Spent: ₹{total}\n")

# Smart Feature 2: Expense delete karne ka function
def delete_expense(expenses):
    if not expenses:
        print("📂 No expenses to delete.\n")
        return
    
    view_expenses(expenses)
    try:
        choice = int(input("Enter the sr. no. of the expense you want to delete: "))
        if 1 <= choice <= len(expenses):
            removed = expenses.pop(choice - 1)
            save_expenses(expenses)
            print(f"🗑️ Deleted: ₹{removed['amount']} for {removed['category']}\n")
        else:
            print("❌ Invalid number!\n")
    except ValueError:
        print("❌ Please enter a valid number.\n")

def main():
    expenses = load_expenses()
    while True:
        print("=== Expense Tracker Menu ===")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Delete Expense")
        print("4. Exit")
        choice = input("Choose an option (1-4): ")
        
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            delete_expenses(expenses)
        elif choice == "4":
            print("Exiting... Great job building your project!")
            break
        else:
            print("❌ Invalid choice, please choose between 1 to 4.\n")

if __name__ == "__main__":
    main()