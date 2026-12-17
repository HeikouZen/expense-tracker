# Expense Tracker - Installment 6
# Author: Baruelo Rafael M.
# A simple program for tracking and managing expenses.

def print_banner():
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("\t\tInstallment 6")
    print("=" * 40)


def print_menu():
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    print("-" * 40)
    print(f"Made by: {name}\t|\tInstallment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    return subtotal * (tax_percent / 100)


def size_message(amount):
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    item = input("Item? ")

    try:
        amount = float(input("Amount? "))
    except ValueError:
        print("Please enter a number, e.g. 4.50")
        return

    category = input("Category? ")

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("\t" + size_message(amount))


def show_expenses(expenses):
    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for count, expense in enumerate(expenses, start=1):
            print(
                f"\t{count}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']:.1f}"
            )


def show_total(expenses, tax_percent, budget):
    subtotal = 0.0
    count = len(expenses)

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    over_budget = total > budget

    print("\tExpenses:\t", count)
    print(f"\tSubtotal:\t${subtotal:.1f}")
    print(f"\tTax ({tax_percent:.1f}%):\t${tax:.1f}")
    print(f"\tGrand total:\t${total:.1f}")

    if over_budget:
        print(f"\tOver budget by ${total - budget:.1f}!")

    elif total > budget * 0.90:
        print(f"\tCareful: only ${left:.1f} left.")

    else:
        print(f"\tWithin budget. ${left:.1f} left.")

    print("-" * 40)


def main():
    name = "Baruelo Rafael M."
    expenses = []

    print_banner()

    name = input("\nWhat's your name? ")

    while True:
        try:
            tax_percent = float(input("Tax rate %? "))
            break
        except ValueError:
            print("Please enter a number, e.g. 4.50")

    while True:
        try:
            budget = float(input("Your budget? "))
            break
        except ValueError:
            print("Please enter a number, e.g. 4.50")

    print(f"Welcome, {name}!")

    print_menu()

    while True:
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
            break

        else:
            print("Please choose 1, 2, 3 or 4.")


main()
