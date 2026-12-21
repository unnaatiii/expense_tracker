
import csv
from datetime import date
from expense import Expenses

def main():

    # #giving the file path
    expenses_file_path="expenses.csv"
    budget_file_path = "budget.txt"
    budget = get_monthly_budget(budget_file_path)

    # #take input from users
    expense= get_user_expense()
    
    # #record it in a file
    save_exp_to_file(expense, expenses_file_path)

    #read the file & summarize all the expenses
    summarize_exp(expenses_file_path, budget)

def get_monthly_budget(budget_file_path):
    try:
        with open(budget_file_path, "r") as f:
            budget = float(f.read().strip())
            if budget >= 0:
                print(f"Using saved monthly budget: ₹{budget:.2f}")
                return budget
    except (FileNotFoundError, ValueError):
        pass

    while True:
        try:
            budget = float(input("Enter your monthly budget in ₹: "))
            if budget < 0:
                raise ValueError
            with open(budget_file_path, "w") as f:
                f.write(str(budget))
            return budget
        except ValueError:
            print("Please enter a valid, non-negative amount.")

def get_user_expense():
    print (F"getting user expense")
    expense_name= input ("Enter the Expense name: ")
    while True:
        try:
            expense_amount = float(input("Enter the Amount spend on this: "))
            if expense_amount < 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid, non-negative amount.")
    print (f"You've entered {expense_name}, of ₹{expense_amount}")
    expense_categories = [
    "🍔 Food",
    "🏠 Home",
    "💼 Work",
    "🎉 Fun",
    "✨ Misc"
]
    #creatung a list for user to choose
    while True:
        print("select a Category: ")
        for i, category_name in enumerate(expense_categories):
            print (f"{i+1}, {category_name}")

        value_range=f"[1-{len(expense_categories)}]"
        selected_index=int (input(f"Enter the Category Number{value_range}: ")) -1

# making sure the selected number falls within the limit, else we ask users to re-enter
        if selected_index in range(len(expense_categories)):
         #selected_category = expense_categories[selected_index]
         selected_category=expense_categories[selected_index]
         print(f"You made an expense of ₹{expense_amount} for {expense_name} under the category {selected_category}")
         new_expense= Expenses(name=expense_name, category=selected_category, amount=expense_amount )
         return new_expense
         
        else:
            print("invalid selection! Retry")
    
    
def save_exp_to_file(expense : Expenses, expenses_file_path):
    print (F"saving the expense: {expense} to {expenses_file_path}")
    with open(expenses_file_path, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([expense.name, expense.amount, expense.category, date.today().isoformat()])
    
def summarize_exp(expenses_file_path, budget):
    print (F"summarizing user expense")
    today = date.today()
    current_month_expenses = []
    with open(expenses_file_path, "r") as f:
        for row in csv.reader(f, skipinitialspace=True):
            if len(row) < 3:
                continue
            expense_name, expense_amount, expense_category = row[:3]
            # Older records have no date; retain them in this month's total.
            expense_date = date.fromisoformat(row[3].strip()) if len(row) >= 4 else today
            line_expense= Expenses(name=expense_name , amount=float (expense_amount) , category=expense_category)
            if expense_date.year == today.year and expense_date.month == today.month:
                current_month_expenses.append(line_expense)
           
    amount_by_category = {}
    for expense in current_month_expenses:
        key= expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount

    print("Expenses By Category: ")
    for key, amount in amount_by_category.items():
        print(f" {key} : ₹{amount:.2f}")

    total_spent=sum(ex.amount for ex in current_month_expenses)
    print (f"You've spent ₹{total_spent:.2f} this month!")

    remaining_budget = budget - total_spent #show the budget available in hand
    if (budget>total_spent):
        print(f"You are still left with ₹{remaining_budget} in hands!")
    else:
        print(f"ops! you're going over budget {total_spent-budget}")

    days_left = (date(today.year + (today.month == 12), today.month % 12 + 1, 1) - today).days
    daily_remaining = remaining_budget / days_left
    print(f"Daily budget remaining for the rest of this month (including today): ₹{daily_remaining:.2f}")

if __name__ == "__main__":
    main()
