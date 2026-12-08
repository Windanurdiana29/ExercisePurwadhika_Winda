"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]
# Write your solution below
# Function 1: Menampilkan semua expenses
def show_expenses(expenses):
    print("All Expenses")

    for expense in expenses:
        print(f"{expense['category']} : Rp{expense['amount']}")


# Function 2: Menghitung total expenses
def calculate_total(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"\nTotal Expense: Rp{total}")


# Function 3: Mencari highest expense
def highest_expense(expenses):
    highest = expenses[0]

    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense

    print("\nHighest Expense")
    print(f"Category : {highest['category']}")
    print(f"Amount   : Rp{highest['amount']}")


# Call all functions
show_expenses(expenses)
calculate_total(expenses)
highest_expense(expenses)