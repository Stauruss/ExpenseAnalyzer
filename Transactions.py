import datetime
class Transaction():
    def __init__(self,id,amount,description,category,date = datetime.datetime.today(),type_of_txn = ""):
        self.id = id
        self.amount = amount
        self.description = description
        self.category = category
        self.date = date
        if amount > 0:
            self.type_of_txn = "Income"
        elif amount < 0:
            self.type_of_txn = "Expense"
        else:
            self.type_of_txn = ("Neutral")

    def __str__(self):
        return f"Amount: {self.amount} \nDate: {self.date.strftime("%Y-%m-%d")} \nDescription: {self.description} \nCategory: {self.category} \nType: {self.type_of_txn}"

    def to_dict(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "description": self.description,
            "category": self.category,
            "date": str(self.date.strftime("%Y-%m-%d")),
            "type_of_txn": self.type_of_txn
        }