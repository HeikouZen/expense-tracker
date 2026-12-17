# Expense Tracker - Installment 7
# Author: Baruelo Rafael M.
# A simple program for tracking and managing expenses.


def print_banner():
    """Prints the program banner."""
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("\t\tInstallment 7")
    print("=" * 40)


def print_menu():
    """Prints the main menu.""" ## okay i forgot to add these on the last installment bruh HELL NAW ToT niche rule
    print("\nMAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")


def print_footer(name):
    """Prints the program footer."""
    print("-" * 40)
    print(f"Made by: {name}\t|\tInstallment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculates and returns the tax."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Returns a message based on expense size."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Asks repeatedly until the user enters a number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("\tPlease enter a number, e.g. 4.50")


def load_expenses():
    """Loads saved expenses from the CSV file."""
    expenses = []

    try:
        file = open("expenses.csv", "r")

        for line in file:
            line = line.strip()

            if line == "":
                continue

            parts = line.split(",")

            item = parts[0]
            amount = float(parts[1])
            category = parts[2]

            expense = {
                "item": item,
                "amount": amount,
                "category": category
            }

            expenses.append(expense)

        file.close()

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Saves all expenses to the CSV file."""
    file = open("expenses.csv", "w")

    for expense in expenses:
        file.write(
            f"{expense['item']},"
            f"{expense['amount']},"
            f"{expense['category']}\n"
        )

    file.close()


def add_expense(expenses):
    """Adds an expense and saves the updated list."""
    item = input("Item? ").strip().replace(",", "")

    amount = ask_number("Amount? ")

    category = input("Category? ").strip().lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)

    print("\t" + size_message(amount))

    save_expenses(expenses)


def show_expenses(expenses):
    """Displays all saved expenses."""
    if len(expenses) == 0:
        print("\tNo expenses yet.")

    else:
        for count, expense in enumerate(expenses, start=1):
            print(
                f"\t{count}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']:.2f}"
            )


def show_total(expenses, tax_percent, budget):
    """Calculates and displays expense totals."""
    subtotal = 0.0
    count = len(expenses)

    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    over_budget = total > budget

    print("\tExpenses:", count)
    print(f"\tSubtotal: ${subtotal:.2f}")
    print(f"\tTax ({tax_percent:.1f}%): ${tax:.2f}")
    print(f"\tGrand total: ${total:.2f}")

    if over_budget:
        print(f"\tOver budget by ${total - budget:.2f}!")

    elif total > budget * 0.90:
        print(f"\tCareful: only ${left:.2f} left.")

    else:
        print(f"\tWithin budget. ${left:.2f} left.")

    print("-" * 40)


def main():
    """Runs the expense tracker program."""
    expenses = []

    print_banner()

    expenses = load_expenses()

    name = input("\nWhat's your name? ").strip().title()

    tax_percent = ask_number("Tax rate %? ")

    budget = ask_number("Your budget? ")

    print(f"Welcome, {name}!")

    print_menu()

    while True:
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            show_expenses(expenses)

        elif choice == "3":
            show_total(expenses, tax_percent, budget)

        elif choice == "4":
            print(f"\tGoodbye, {name}!")
            print_footer("Baruelo Rafael M.")
            break

        else:
            print("\tPlease choose 1, 2, 3 or 4.")


main()
