# Simple Expense Tracker

income = 0
expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. Show Summary")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        income = float(input("Enter your income: "))

    elif choice == "2":
        name = input("Expense name: ")
        amount = float(input("Amount: "))
        expenses.append((name, amount))

    elif choice == "3":
        total_expense = 0

        print("\n--- Expenses ---")
        for e in expenses:
            print(f"{e[0]} : {e[1]}")
            total_expense += e[1]

        balance = income - total_expense

        print("\nTotal Income:", income)
        print("Total Expense:", total_expense)
        print("Balance:", balance)

    elif choice == "4":
        print("Thank you for using Expense Tracker 👍")
        break

    else:
        print("Invalid choice! Try again.")
