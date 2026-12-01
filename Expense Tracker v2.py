import json 
import os 

if os.path.exists("expenses.json"):
    with open("expenses.json","r")as file:
        expenses = json.load(file)

else:
    expenses = []

print(expenses)

print("1. Add Expense")
print("2. View Expenses")
print("3. Save and Exit")

choice = int(input("Enter your choice: "))

total=0

if choice == 1:
    name=input("Enter the name of the expense: ")
    amount=float(input("Enter the amount of the expense: "))
    category=input("Enter the category of the expense: ")

    nexpenses={"name": name, "amount": amount, "category": category}
    expenses.append(nexpenses)

    with open("expenses.json","w") as file:
        json.dump(expenses,file,indent=5)

elif choice == 2:
    print("-------------Your Expenses-------------")
    for expense in expenses:
        print(f"Name: {expense['name']}, Amount: {expense['amount']}, (Category: {expense['category']})")
        total += expense['amount']
    print(f"Total Expenses: {total}")

elif choice == 3:
    print("Your data has been saved. Exiting the program...")   

else:
    print("Invalid choice. Please try again.")         