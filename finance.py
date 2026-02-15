from datetime import datetime
class Finance:

    def __init__(self):
        self.debtors = []
        self.creditors = []
        self.revenue = []
        self.expenses = []

    def add_debtor(self, name, amount, date):
        debtor = {
            "name": name,
            "amount": amount,
            "date": date
        }
        self.debtors.append(debtor)

    def add_creditor(self, name, amount):
        creditor = {
            "name": name,
            "amount": amount
        }
        self.creditors.append(creditor)

    def total_revenue(self):
        return sum(self.revenue)

    def total_expenses(self):
        return sum(self.expenses)

    def profit(self):
        return self.total_revenue() - self.total_expenses()

    def overdue_debtors(self):
        today = datetime.now()
        overdue = []

        for debtor in self.debtors:
            debt_date = datetime.strptime(debtor["date"], "%Y-%m-%d")
            days = (today - debt_date).days

            if days > 30:
                overdue.append(debtor)

        return overdue
