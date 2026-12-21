# Expense Tracker

A simple command-line expense tracker written in Python. Add an expense, save it locally, and see your spending by category, your current month's total, and the budget left for the rest of the month.

## Requirements

- Python 3.8 or later
- No third-party packages are required

## Run the tracker

1. Download or clone this repository and open a terminal in the project folder.
2. Start the program:

   ```bash
   python3 expense_tracker.py
   ```

3. On the first run, enter your monthly budget when prompted. The tracker saves it in `budget.txt` and reuses it on later runs.
4. Enter an expense name and amount, then choose a category from the numbered list.
5. The tracker saves the expense and prints a summary.

## What the summary shows

- Spending by category for the current month
- Total spending for the current month
- Monthly budget remaining (which can be negative if you went over budget)
- A daily remaining budget, calculated as the monthly budget remaining divided by the number of calendar days left in the month, including today

Only expenses dated in the current month are included in the summary. Existing records without a date are treated as belonging to the current month for compatibility.

## Local data files

- `expenses.csv` stores expense names, amounts, categories, and dates. Each new run adds an expense; existing entries are kept.
- `budget.txt` stores the monthly budget. To change it, edit this file and enter the new amount, or delete the file so the program asks for a budget again.

These files are created in the folder from which you run the program. Keep them if you want to preserve your local data. Avoid committing personal expense records or budget details to a public repository.

## Categories

Choose one of the categories offered by the program: Food, Home, Work, Fun, or Misc.
