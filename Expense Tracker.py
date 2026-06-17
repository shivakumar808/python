import numpy as np
import pandas as pd

data={"Date":[],
      "Category":[],
      "Description":[],
      "Amount":[]}

def add_expense(data):
    date=input("Enter Date: ")
    data["Date"].append(date)
    category=input("Enter category: ")
    data["Category"].append(category)
    description=input("Enter description: ")
    data["Description"].append(description)
    amount=int(input("Enter amount: "))
    data["Amount"].append(amount)
    print("Expense is added succesfully")

def view(data):
    if(len(data['Amount'])==0):
        print("No Expenses Added")
    else:
        df=pd.DataFrame(data)
        print(df)

def total_spending(data):
    if(len(data['Amount'])==0):
        print("No Expenses Added")
    else:
        print(f"Total Spending={np.sum(data["Amount"])}")

def main():
    while(True):
        print("**********")
        print("** MENU **")
        print("**********")
        print("1.Add Expense")
        print("2.View All Expenses")
        print("3.View Total Spending")
        print("4.Exit")

        choice=input("Please Enter Your Choice: ")

        match choice:
            case "1":
                add_expense(data)
            case "2":
                view(data)
            case "3":
                total_spending(data)
            case "4":
                print("Thank you for using Expense Tracker!")
                break
            case _:
                print("Invalid choice ,Please Try Again")

main()