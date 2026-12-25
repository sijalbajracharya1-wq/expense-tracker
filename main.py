expenses=[]

def add_expenses():
    a=input("Enter a amount:")
    c=input("Enter a category:")
    n=input("Note:")
    d={
        "amount":a,
        "category":c,
        "Note":n
    }
    expenses.append(d)
    

def show_expenses():
    for i in expenses:
         print(i["amount"], "|", i["category"], "|", i["Note"])


def total_expenses():
    total=0
    for i in expenses:
        total = total + float(i["amount"])
    print("Total =",total)

while True:
    print("1.Add expenses","\t2.Show expenses","\t3. Total expenses","\t5.Exit")
    choice=input("Enter a choice: ")

    if choice == "1":
        add_expenses()

    elif choice == "2":
        show_expenses()

    elif choice == "3":
        total_expenses()

    elif choice == "5":
        break
    else:
        print("Invalid choice")
    

