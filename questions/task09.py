
expenses = []

valid_categories = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others"
]


# Function 1: Add Expense
def add_expense(expenses):
    category = input("Category: ")

    if category not in valid_categories:
        print("Invalid category!")
        return

    amount = int(input("Amount: "))

    expense = {
        "category": category,
        "amount": amount
    }

    expenses.append(expense)

    print("Expense added successfully!")


# Function 2: Show Expenses
def show_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses recorded.")
        return

    for expense in expenses:
        print(f"{expense['category']} : Rp{expense['amount']}")


# Function 3: Calculate Total
def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"Total Expense: Rp{total}")


# Function 4: Search Expense
def search_expense(expenses):
    category = input("Enter category: ")

    found = False

    for expense in expenses:
        if expense["category"] == category:
            print(f"{expense['category']} : Rp{expense['amount']}")
            found = True

    if found == False:
        print("Expense not found.")


# Function 5: Save Expenses
def save_expenses(expenses):
    with open("data/expenses.txt", "w") as file:
        for expense in expenses:
            file.write(
                f"{expense['category']},{expense['amount']}\n"
            )

    print("Expenses successfully saved.")


# Main Menu
while True:
    print("\n========== Expense Tracker ==========")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expense")
    print("4. Search Expense")
    print("5. Save Expenses")
    print("6. Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_expense(expenses)

    elif choice == "2":
        show_expenses(expenses)

    elif choice == "3":
        calculate_total(expenses)

    elif choice == "4":
        search_expense(expenses)

    elif choice == "5":
        save_expenses(expenses)

    elif choice == "6":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please choose 1-6.")
