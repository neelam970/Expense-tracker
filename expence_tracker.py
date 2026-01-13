Expenselist=[]
print("welcome to Expense tracker")
while True:
    print("1.Add Expenses")
    print("2.View expenses")
    print("3.See total spent amount")
    print("4. EXIT")

    choice=int(input("enter your choice:"))
 #Add expenses
    if (choice==1):
        date=input("enter your date of spending: ")
        category=input("enter the type of things you have bought: ")
        discription=input("describe your product which had bought: ")
        amount=float(input("enter the amount: "))
        expense={"date":date,
            "category":category,
            "discription":discription,
            "amount":amount
         }
        Expenselist.append(expense)
        print("All the expense is added successfully!")
    #View expence
    elif(choice==2):
       if(len(Expenselist)==0):
          print("please first add expenses ")
       else:
          print("This is your whole expense")
          count=1
          for eachexpense in Expenselist:  
               print(f"expense_no{count}->{eachexpense["date"]},{eachexpense["category"]},{eachexpense["discription"]},{eachexpense["amount"]}")
               count=count+1
    #total spending 
    elif(choice==3):
        total=0
        for eachexpenses in Expenselist:
            total=total+eachexpenses["amount"] 
        print("total spent:",total)
    #exist
    elif(choice==4):
        print("Thankyou for choosing our platform")
        break
    else:
       print("invalid input,try again")

 