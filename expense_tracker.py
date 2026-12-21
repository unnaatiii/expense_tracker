
import csv
from typing import List

from expense import Expenses

def main():
    print(f"Running expense tracker!")
    # #giving the file path
    expenses_file_path="expenses.csv"
    budget = 1000

    # #take input from users
    # expense= get_user_expense()
    
    # #record it in a file
    # save_exp_to_file(expense, expenses_file_path)

    #read the file & summarize all the expenses
    summarize_exp(expenses_file_path, budget)

def get_user_expense():
    print (F"getting user expense")
    expense_name= input ("Enter the Expense name: ")
    expense_amount= float (input ("Enter the Amount spend on this: "))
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
    with open(expenses_file_path, "a") as f:
        f.write(f"{expense.name}, {expense.amount}, {expense.category}\n")
    
def summarize_exp(expenses_file_path, budget):
    print (F"summarizing user expense")
    expenses: List [Expenses]=[] #created a blank list
    with open(expenses_file_path, "r") as f:
        lines= f.readlines()
        for line in lines:
            clean_line = line.strip()  #using stip to clean the lines
            expense_name, expense_amount, expense_category = clean_line.split(",") #split the output in diff columns using the comma sperator
            line_expense= Expenses(name=expense_name , amount=float (expense_amount) , category=expense_category)
           
            expenses.append(line_expense) #add new item to the list
        
    amount_by_category = {}
    for expense in expenses:
        key= expense.category
        if key in amount_by_category:
            amount_by_category[key] += expense.amount
        else:
            amount_by_category[key] = expense.amount

    print("Expenses By Category: ")
    for key, amount in amount_by_category.items():
        print(f" {key} : ₹{amount:.2f}")

    total_spent=sum([ex.amount for ex in expenses])
    print (f"You've spent ₹{total_spent:.2f} this month!")

    remaining_budget = budget - total_spent #show the budget available in hand
    if (budget>total_spent):
        print(f"You are still left with ₹{remaining_budget} in hands!")
    else:
        print(f"ops! you're going over budget {total_spent-budget}")

if __name__ == "__main__":
    main()