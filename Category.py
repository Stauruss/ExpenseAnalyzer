class Category:
    def __init__(self,name,budget_limit):
        self.name = name
        self.budget_limit = budget_limit

    def __str__(self):
        return f"Category: {self.name} |Budget limit: {self.budget_limit}\n"

    def is_over_budget(self, current_spent):
        return current_spent > self.budget_limit

    def to_dict(self):
        return {
            "name": self.name,
            "budget_limit": self.budget_limit
        }