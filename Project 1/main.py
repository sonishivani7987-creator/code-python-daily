# Mini Project – Expense Tracker

expenses = []  # list of all expenses  in form of dictionary 
print(" welcome to expense tracker  :  kharcha kam kiya karo ")

while True:
    print("====MENU====")
    print("1. Add Expense")
    print("2. View  All Expenses")
    print("3. View Total Expense")
    print("4. Exit") 

    choice  = int(input("Enter your choice : "))



    # add expense

    if(choice == 1):
        date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category (e.g., Food, Transport): ")
        discription = input("Enter description: ")
        amount = float(input("Enter amount: "))

        expense = {
            "date": date,
            "category": category,
            "description": discription,
            "amount": amount
        }
        expenses.append(expense)
        print(" /n Expense added successfully!")




    # view all expenses
    elif(choice == 2):
        if( len(expenses) == 0):
            print("No expenses recorded yet.")
        else:
            print(" this is your all expenses")
            count = 1
            for expense in expenses:
                print(f"expense number{count}-> {expense["date"]}, {expense["category"]}, {expense["description"]}, ${expense["amount"]}")
                count = count + 1



    # view total expense
    elif(choice == 3):
        total = 0
        for expense in expenses:
            total += expense["amount"]
        print(f"Total Expense: ${total}")


    # exit
    elif(choice == 4):
            print("Exiting Expense Tracker. Goodbye!")
            break  # exit the loop and program
    else:
            print("Invalid choice. Please try again.")