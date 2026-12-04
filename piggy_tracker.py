import os
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt


class PiggyTracker:
    """Manages monthly budget, expenses, Piggy's mood, badges, CSV storage, and charts."""

    CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")  # Required tuple

    def __init__(self, budget, csv_filename="expenses.csv"):
        if budget <= 0:
            raise ValueError("Budget must be greater than zero.")
        self.budget = float(budget)
        self.csv_filename = csv_filename
        self.expenses = []  # Required list of dictionaries
        self.load_expenses()

    def load_expenses(self):
        """Loads existing expenses from CSV if the file exists."""
        if not os.path.exists(self.csv_filename):
            return
        try:
            df = pd.read_csv(self.csv_filename)
            if not df.empty:
                self.expenses = df.to_dict(orient="records")
                print(f"Loaded {len(self.expenses)} existing expense(s) from '{self.csv_filename}'.")
        except Exception as e:
            print(f"Warning: Could not load '{self.csv_filename}' ({e}). Starting fresh.")

    def save_expenses(self):
        """Saves all expenses to CSV using Pandas."""
        if self.expenses:
            df = pd.DataFrame(self.expenses)
        else:
            df = pd.DataFrame(columns=["date", "amount", "category", "note"])
        df.to_csv(self.csv_filename, index=False)
        print(f"Expenses saved to '{self.csv_filename}'.")

    def add_expense(self, amount, category, note):
        """Validates and adds a new expense with today's date."""
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        matched_cat = None
        for cat in self.CATEGORIES:
            if cat.lower() == category.strip().lower():
                matched_cat = cat
                break

        if matched_cat is None:
            raise ValueError(f"Invalid category. Choose from: {', '.join(self.CATEGORIES)}")

        today_str = datetime.now().strftime("%Y-%m-%d")
        expense_record = {
            "date": today_str,
            "amount": round(float(amount), 2),
            "category": matched_cat,
            "note": note.strip() if note.strip() else "No note",
        }
        self.expenses.append(expense_record)

    def get_summary(self):
        """Returns total spent, money left, and percentage of budget used."""
        total_spent = sum(item["amount"] for item in self.expenses)
        money_left = self.budget - total_spent
        pct_used = (total_spent / self.budget) * 100
        return round(total_spent, 2), round(money_left, 2), round(pct_used, 2)

    def get_piggy_mood(self):
        """Determines Piggy's mood and message based on budget percentage used."""
        _, _, pct_used = self.get_summary()

        if pct_used < 50:
            return "Happy", "Great going!"
        elif pct_used < 80:
            return "Okay", "Keep an eye on it."
        elif pct_used <= 100:
            return "Worried", "Slow down!"
        else:
            return "Broke", "Piggy is empty!"

    def get_badges(self):
        """Returns a list of earned badges based on expense count and budget usage."""
        count = len(self.expenses)
        _, _, pct_used = self.get_summary()
        badges = []

        if count >= 1:
            badges.append("First Step")
        if count >= 10:
            badges.append("Record Keeper")
        if count >= 10 and pct_used < 80:
            badges.append("Smart Saver")

        return badges

    def show_pie_chart(self):
        """Draws a Matplotlib pie chart of spending by category."""
        if not self.expenses:
            print("No expenses recorded yet to plot a chart.")
            return

        df = pd.DataFrame(self.expenses)
        category_totals = df.groupby("category")["amount"].sum()

        plt.figure(figsize=(7, 7))
        plt.pie(
            category_totals.values,
            labels=category_totals.index,
            autopct="%1.1f%%",
            startangle=90,
        )
        plt.title("Monthly Spending by Category")
        plt.tight_layout()
        plt.show()