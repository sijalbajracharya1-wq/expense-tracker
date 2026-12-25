import os
import pandas as pd

if os.path.exists("expenses.csv"):
    expenses = pd.read_csv("expenses.csv", keep_default_na=False).to_dict("records")
else:
    expenses = []

def save_expenses():                       
    df = pd.DataFrame(expenses, columns=["amount", "category", "Note"])
    df.to_csv("expenses.csv", index=False)



def add_expenses():
    try:
        a=float(input("Enter a amount:"))
    except ValueError:
        print("Please type a number")
        return
    c=input("Enter a category:")
    n=input("Note:")
    d={
        "amount":a,
        "category":c,
        "Note":n
    }
    expenses.append(d)
    save_expenses()

def show_expenses():
    for number, i in enumerate(expenses, start=1):
        print(number,".", i["category"], "- Rs", i["amount"],"(",i["Note"],")")


def total_expenses():
    total=0
    for i in expenses:
        total = total + float(i["amount"])
    print("Total =",total,"\n")


def delete_expenses():
   show_expenses()
   num=input("Enter a number to delete")
   if num.isdigit() and 1<=int(num)<=len(expenses) :
       expenses.pop(int(num)-1)
       save_expenses()
       print(int(num),"no. is deleted")
   else:
       print("Invalid number")

while True:
    print("|------------EXPENSE TRACKER------------|")
    print("|1.Add expenses\t","\t2.Show expenses |")
    print("|3. Total expenses\t","\t5.Exit  |")
    print("|          4.Delete expenses            |")
    choice=input("\nEnter a choice: ")

    if choice == "1":
        add_expenses()

    elif choice == "2":
        show_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "4":
        delete_expenses()

    elif choice == "5":
        break
    else:
        print("Invalid choice")
    

