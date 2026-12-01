class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({'amount': amount, 'description': description})

    def get_balance(self):
        total = 0
        for item in self.ledger:
            total += item['amount']
        return total

    def check_funds(self, amount):
        if self.get_balance() >= amount:
            return True
        else:
            return False

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        else:
            return False

    def transfer(self, amount, category):
        if self.withdraw(amount, f"Transfer to {category.name}"):
            category.deposit(amount, f"Transfer from {self.name}")
            return True
        else:
            return False

    def __str__(self):
        title = f"{self.name:*^30}\n"
        items = ""
        for entry in self.ledger:
            desc = f"{entry['description'][:23]:<23}"
            amt = f"{entry['amount']:>7.2f}"
            items += f"{desc}{amt}\n"
        total = f"Total: {self.get_balance():.2f}"
        return title + items + total


def create_spend_chart(categories):
    spent = []
    for category in categories:
        total_spent = 0
        for item in category.ledger:
            if item['amount'] < 0:
                total_spent += abs(item['amount'])
        spent.append(total_spent)

    total_all = sum(spent)
    percentages = []
    for amount in spent:
        pct = int(((amount / total_all) * 100) // 10) * 10 if total_all > 0 else 0
        percentages.append(pct)

    lines = ["Percentage spent by category"]

    for level in range(100, -1, -10):
        row = f"{level:>3}| "
        for pct in percentages:
            if pct >= level:
                row += "o  "
            else:
                row += "   "
        lines.append(row)

    dashes = "    " + "-" * (len(categories) * 3 + 1)
    lines.append(dashes)

    max_len = max(len(category.name) for category in categories)
    for i in range(max_len):
        row = "     "
        for category in categories:
            if i < len(category.name):
                row += category.name[i] + "  "
            else:
                row += "   "
        if i < max_len - 1:
            lines.append(row)
        else:
            lines.append(row.rstrip() + "  ")

    return "\n".join(lines)