''' Mini Prohject - Expense Tracker
Create a console-based Expense Tracker program in python that allow user to reord daily expenses and view summaries
like total spending. UUse only the concepts like(loop, conditionals,lists,dictionaries and basic input/output)

You are required to build a simple personal finance management tool. The program should allow user to:
1.Add an expense with details like data, categopry, description and amount.
2.View all recorded expenses in a clean format
3.calculate total spending so far
4.exit the program gracefully when the chooses to.'''

#EXPENSE TRACKER PROJECT:
expensesList=[] #list of all expenses in form of dictionary
print("Welcome to Expense Tracker!")
while True:  # while true chlta rahga jb tk user 4 dekr, break hojayega exit na hojaye jb tk, bina 4 diya yeh chlta rahega.
    print("****MENU****")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Amount spent")
    print("4. Exit")

    choice= int(input("Enter your choice: "))
    #ADD EXPENSE
    if(choice==1):
        date=input("Enter the date? ")
        category=input("which category of spending? (Food, Travel, Books, etc.): ")
        description=input("Enter short description of the category: ")
        amount= float(input("enter the total amount spent: "))

        expense={"date":date,"category":category,"description":description,"amount":amount}
        expensesList.append(expense)
        print("\nDone Bro, Expense is added successfully!!")
    #View All Expenses:
    elif (choice==2):
        if (len(expensesList)==0):
            print("No expenses added, not purchased anything!!")
        else:
            print("This is your expense: ")
            count=1
            for eachspending in expensesList:
                print(f"Expense Number {count} -> {eachspending["date"]}, {eachspending["category"]}, {eachspending["description"]}, {eachspending["amount"]}")
                count+=1
    #View Total Spending
    elif (choice==3):
        total=0
        for eachspending in expensesList:
            total=total+eachspending["amount"]
        print("\nTOTAL SPENDING =",total)

    #EXIT
    elif(choice==4):
        print("Thanks for using our system!!")
        break
    else:
        print("Invalid Choice entered, TRY AGAIN!!")