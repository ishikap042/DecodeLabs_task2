# Expense Tracker

expenses = []

def menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Expense")
    print("4. Exit")

while True:
    menu()

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        category = input("Enter expense category: ")
        amount = float(input("Enter expense amount: "))

        expenses.append({
            "category": category,
            "amount": amount
        })

        print("Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            print("\nExpense List")
            print("-" * 30)
            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. Category: {expense['category']}")
                print(f"   Amount: Rs. {expense['amount']:.2f}")
            print("-" * 30)

    elif choice == "3":
        total = 0
        for expense in expenses:
            total += expense["amount"]

        print(f"Total Expense: Rs. {total:.2f}")

    elif choice == "4":
        print("Thank you for using Expense Tracker.")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 4.")