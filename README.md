# Save the Penny (Personal Expense Tracker)

A gamified, menu-driven Python expense tracker featuring a virtual pet, **Piggy**, whose mood changes dynamically based on monthly budget usage, complete with achievement badges, CSV persistence, and category-wise spending visualization.

## Features Implemented
- **Budget & Expense Tracking:** Validates positive budget and expense entries, categorizes spending (`Food`, `Travel`, `Study`, `Fun`, `Other`), and automatically records the current date.
- **Piggy's Mood System:**
  - **Below 50% budget used:** Happy — *"Great going!"*
  - **50% to below 80% used:** Okay — *"Keep an eye on it."*
  - **80% to 100% used:** Worried — *"Slow down!"*
  - **Above 100% used:** Broke — *"Piggy is empty!"*
- **Achievement Badges:** Unlocks **First Step** (1+ expense), **Record Keeper** (10+ expenses), and **Smart Saver** (10+ expenses with less than 80% budget used).
- **Persistent CSV Storage:** Automatically saves expenses to `expenses.csv` on exit and reloads them on startup using Pandas.
- **Spending Visualization:** Generates a category-wise pie chart using Matplotlib.

## Spending Breakdown Chart
![Monthly Spending by Category](spending_pie.png)

## Files Included
- `main.py` — Interactive CLI menu and input validation loop.
- `piggy_tracker.py` — User-defined module containing the `PiggyTracker` class.
- `expenses.csv` — Saved monthly expense records.
- `spending_pie.png` — Pie chart showing expenses by category.
