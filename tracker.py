# Laboratory 6 - Installment 7
# Author: SOPIA MAGPANTAY


def print_banner():
    """Print the program banner."""
    print("=" * 40)
    print("\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)


def print_menu():
    """Print the main menu."""
    print(
        "MAIN MENU\n"
        "\t[1] Add an expense\n"
        "\t[2] View all expenses\n"
        "\t[3] Show total spent\n"
        "\t[4] Exit"
    )


def print_footer(name):
    """Print the footer with the author's name."""
    print("-" * 40)
    print(f"Made by: {name}  |  Installment 7")
    print("=" * 40)


def ask_number(prompt):
    """Ask until the user types a number. Return it as a float."""
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Please enter a number, e.g. 4.50")



def load_expenses():
    """Load saved expenses from the CSV file."""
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

            expenses.append({
                "item": item,
                "amount": amount,
                "category": category
            })

        file.close()

        print(f"Loaded {len(expenses)} saved expenses.")

    except FileNotFoundError:
        print("No saved expenses yet.")

    return expenses


def save_expenses(expenses):
    """Save all expenses to the CSV file."""
    file = open("expenses.csv", "w")

    for expense in expenses:
        file.write(
            f"{expense['item']},{expense['amount']},{expense['category']}\n"
        )

    file.close()




def calculate_tax(subtotal, tax_percent):
    """Return the tax for a subtotal."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message for one expense."""
    if amount > 200:
        return "  Huge expense - are you sure?"
    elif amount > 100:
        return "  Big expense."
    elif amount > 50:
        return "  Moderate expense."
    else:
        return "  Small expense."



def add_expense(expenses):
    """Ask for one expense and add it to the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()

    # was the expense before this one big?
    previous_big = len(expenses) > 0 and expenses[-1]["amount"] > 100

    expenses.append({"item": item, "amount": amount, "category": category})

    save_expenses(expenses)

    print(size_message(amount))
    if amount > 100 and previous_big:
        print("  Two big expenses in a row - slow down!")



def show_expenses(expenses):
    """Print all expenses."""
    print("\nYOUR EXPENSES")
    print("-" * 40)

    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for expense in expenses:
            print(
                f"{expense['item']} - "
                f"${expense['amount']:.2f} "
                f"({expense['category']})"
            )




def show_total(expenses, tax_percent, budget):
    """Print the totals and the budget verdict."""
    count = len(expenses)
    subtotal = 0
    for expense in expenses:
        subtotal = subtotal + expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    over_budget = total > budget
    left = budget - total

    print(f"  Expenses:     {count}")
    print(f"  Subtotal:     ${subtotal:.2f}")
    print(f"  Tax ({tax_percent:.1f}%):   ${tax:.2f}")
    print(f"  Grand total:  ${total:.2f}")

    if over_budget:
        print(f"Over budget by ${-left:.2f}!")
    elif total > budget * 0.9:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")



def main():
    """Run the whole tracker."""
    expenses = load_expenses()

    print_banner()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax percent? ")
    budget = ask_number("Budget? ")
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer("SOPIA MAGPANTAY")
        else:
            print("Please choose 1, 2, 3 or 4.")


main()