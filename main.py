from tracker import ExpenseTracker

tracker = ExpenseTracker()

while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Category-wise Total")
    print("5. Exit")

    choice = input("Enter choice: ")

    match choice:

        case "1":
            tracker.add_expense()

        case "2":
            tracker.view_expenses()

        case "3":
            tracker.total_expenses()

        case "4":
            tracker.category_wise_total()

        case "5":
            print("\nExiting... Goodbye!")
            break

        case _:
            print("\nInvalid choice! Try again.")