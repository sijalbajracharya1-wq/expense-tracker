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
        print(i)

while True:
    print("1.Add expenses","\t2.Show expenses")
    choice=input("Enter a choice: ")

    if choice == "1":
        add_expenses()

    elif choice == "2":
        show_expenses()

    else:
        break
    

