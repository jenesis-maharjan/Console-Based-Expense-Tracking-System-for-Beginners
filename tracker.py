import json


class ExpenseTracker:

    def __init__(self):
        self.expenses = []
        self.load_expenses()

    def load_expenses(self):
        try:
            with open("expenses.json", "r") as file:
                self.expenses = json.load(file)
        except FileNotFoundError:
            self.expenses = []

    def save_expenses(self):
        with open("expenses.json", "w") as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self):

        title = input("\nEnter expense title: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category (Food, Travel, Bills, etc.): ")

        expense = {
            "title": title,
            "amount": amount,
            "category": category
        }

        self.expenses.append(expense)
        self.save_expenses()

        print(f"\nExpense '{title}' added successfully!")


    def view_expenses(self):

        if not self.expenses:
            print("\nNo expenses found.")
            return

        print("\n===== ALL EXPENSES =====")

        for index, expense in enumerate(self.expenses, start=1):

            print(f"{index}. {expense['title']} | "
                f"Rs.{expense['amount']} | "
                f"Category: {expense['category']}")

    def total_expenses(self):

        if not self.expenses:
            print("\nNo expenses found.")
            return

        total = 0

        for expense in self.expenses:
            total += expense["amount"]

        print("\n===== TOTAL EXPENSE =====")
        print(f"Total Spending: Rs.{total}")

    def category_wise_total(self):

        category_totals = {}

        for expense in self.expenses:

            category = expense["category"]
            amount = expense["amount"]

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

        print("\n===== CATEGORY TOTAL =====")

        for category, total in category_totals.items():
            print(category, ":", total)