from Transactions import Transaction
from Manager import Manager
from Category import Category

transactions = []
categories = []

expense_manager = Manager(transactions,categories)
expense_manager.load_data()
if expense_manager.transactions:
    id_counter = max(t.id for t in transactions) + 1
else:
    id_counter = 1

while True:
    user_input = input("\n1. Add category. \n2. Add transaction. \n3. List all categories. \n4. List all transactions. \n5. Delete Transaction. \n6.Save & Exit \n-------------------\n")
    if user_input == "1":
        name = input("Enter category name: ")
        budget = float(input("Enter budget limit: "))
        print(expense_manager.add_category(name,budget))
    elif user_input == "2":
        is_expense = input("Is this transaction expense?(y/n)")
        while True:
            if is_expense.casefold() == "y":
                amount = float(input("Enter amount: "))
                amount *= -1
                description = input("Enter a description for the transaction: ")
                category = input("Enter a category for the transaction: ")
                print(expense_manager.add_transaction(id_counter,amount,description,category))
                id_counter += 1
                break
            elif is_expense.casefold() == "n":
                amount = float(input("Enter amount: "))
                description = input("Enter a description for the transaction: ")
                category = input("Enter a category for the transaction: ")
                print(expense_manager.add_transaction(id_counter,amount,description,category))
                id_counter += 1
                break
            else:
                print("Please enter either 'y' or 'n'")
    elif user_input == "3":
        print(expense_manager.list_categories())
    elif user_input == "4":
        print(expense_manager.list_transactions())
    elif user_input == "5":
        id_to_delete = int(input("Enter transaction ID to delete: "))
        print(expense_manager.delete_transaction(id_to_delete))
    elif user_input == "6":
        print("Exiting...")
        expense_manager.save_data()
        break
    else:
        print("Please enter a valid option")