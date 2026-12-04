from piggy_tracker import PiggyTracker


def get_valid_budget():
    """Prompts until the user enters a valid positive number for the monthly budget."""
    while True:
        try:
            budget = float(input("Enter monthly budget:\n>> "))
            if budget <= 0:
                print("Invalid budget. Please enter an amount greater than 0.")
                continue
            return budget
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def display_menu():
    print("\n===== SAVE THE PIGGY =====")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Summary")
    print("4. Piggy's mood")
    print("5. My badges")
    print("6. Pie chart")
    print("0. Save and exit")


def main():
    budget = get_valid_budget()
    tracker = PiggyTracker(budget, "expenses.csv")

    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice:\n>> "))
        except ValueError:
            print("Invalid choice. Please enter a number from 0 to 6.")
            continue

        if choice == 1:
            try:
                amount = float(input("Enter amount:\n>> "))
                print(f"Categories: {', '.join(PiggyTracker.CATEGORIES)}")
                category = input("Enter category:\n>> ")
                note = input("Enter note:\n>> ")
                tracker.add_expense(amount, category, note)
                print("Expense added.")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == 2:
            if not tracker.expenses:
                print("No expenses recorded yet.")
            else:
                print("\n--- All Expenses ---")
                print(f"{'No.':<4} {'Date':<12} {'Category':<10} {'Amount':<10} {'Note'}")
                print("-" * 55)
                for idx, exp in enumerate(tracker.expenses, start=1):
                    print(
                        f"{idx:<4} {exp['date']:<12} {exp['category']:<10} {exp['amount']:<10.2f} {exp['note']}"
                    )

        elif choice == 3:
            spent, left, pct = tracker.get_summary()
            print(f"Total spent: {spent:g}")
            print(f"Money left: {left:g}")
            print(f"Budget used: {pct:g}%")

        elif choice == 4:
            mood, msg = tracker.get_piggy_mood()
            print(f"Piggy is {mood}: {msg}")

        elif choice == 5:
            badges = tracker.get_badges()
            if badges:
                print(f"Badges: {', '.join(badges)}")
            else:
                print("Badges: None earned yet. Add your first expense!")

        elif choice == 6:
            print("Opening spending pie chart...")
            tracker.show_pie_chart()

        elif choice == 0:
            tracker.save_expenses()
            print("Goodbye! Keep saving those pennies.")
            break

        else:
            print("Invalid choice. Please enter a number from 0 to 6.")


if __name__ == "__main__":
    main()