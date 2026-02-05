from Transactions import Transaction
from Category import Category
import json
import datetime

class Manager:
    def __init__(self,transactions,categories):
        self.transactions = transactions
        self.categories = categories

    def get_total_spent(self,category_name):
        spent_counter = 0
        for t in self.transactions:
            if t.category == category_name:
                spent_counter += abs(t.amount)
        return spent_counter

    def add_category(self,name,budget_limit):
        for c in self.categories:
            if c.name == name:
                return f"\nCategory {name} already exists!"
        cat = Category(name, budget_limit)
        self.categories.append(cat)
        return f"\nCategory {name} added successfully!"

    def add_transaction(self,id,amount,description,category):
        trans = Transaction(id,amount, description, category)
        if amount < 0:
            amount *= -1
            total_spent_for_category = amount + self.get_total_spent(category)
            for c in self.categories:
                if c.name == category:
                    if not c.is_over_budget(total_spent_for_category):
                        self.transactions.append(trans)
                        return f"Transaction {trans.id} was successfully added!"
                    else:
                        return f"Transaction {trans.id} cannot be added because you exceeded your budget limit!"
            return f"This category does not exist!"
        else:
            self.transactions.append(trans)
            return f"Transaction {trans.id} was successfully added!"

    def delete_transaction(self,id):
        for t in self.transactions:
            if t.id==id:
                self.transactions.remove(t)
                return f"Transaction [ID: {t.id} Description: {t.description} Amount: {t.amount}] was successfully removed!"
        return f"Error: Transaction [ID: {id}] was not found"

    def list_transactions(self):
        if not self.transactions:
            return f"\nThere are no transactions saved!"
        print("\n----- Transactions -----")
        for t in self.transactions:
            print(f"|ID: {t.id} |Description: {t.description} |Amount: {t.amount} \n")

    def list_categories(self):
        if not self.categories:
            return f"\nThere are no categories saved!"

        print("\n----- Current Categories -----")
        for c in self.categories:
            spent = self.get_total_spent(c.name)
            print(f"|Category: {c.name} |Budget limit: {c.budget_limit} |Spent: {spent} \n")

    def save_data(self):
        temp_trans_list = []
        temp_category_list = []
        for t in self.transactions:
             temp_trans_list.append(t.to_dict())
        for c in self.categories:
            temp_category_list.append(c.to_dict())
        json_data_trans = json.dumps(temp_trans_list,indent=4)
        with open('transactions.json', 'w') as json_file1:
            json_file1.write(json_data_trans)
        json_data_category = json.dumps(temp_category_list,indent=4)
        with open('categories.json', 'w') as json_file2:
            json_file2.write(json_data_category)
        return f"Transactions and categories saved successfully!"

    def load_data(self):
        try:
            with open('transactions.json', 'r') as json_file1:
                temp_trans_load_list = json.load(json_file1)
                for t in temp_trans_load_list:
                    new_obj = Transaction(t["id"], t["amount"], t["description"], t["category"],datetime.datetime.strptime(t["date"], "%Y-%m-%d"))
                    self.transactions.append(new_obj)
                print("Transactions from the past were loaded successfully!")
        except FileNotFoundError:
            self.transactions = []
            print(f"The transactions file does not exist and could not be loaded!")

        try:
            with open('categories.json', 'r') as json_file2:
                temp_cat_load_list = json.load(json_file2)
                for c in temp_cat_load_list:
                    new_obj = Category(c["name"],c["budget_limit"])
                    self.categories.append(new_obj)
                print(f"Categories from the past were loaded successfully!")
        except FileNotFoundError:
            self.categories = []
            return f"The categories file does not exist and could not be loaded!"


