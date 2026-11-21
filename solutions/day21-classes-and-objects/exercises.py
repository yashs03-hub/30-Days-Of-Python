# Day 21: Classes and objects

import math
from collections import Counter

# Level 1

class Statistics:
    def __init__(self, data):
        self.data = list(data)

    def count(self):
        return len(self.data)

    def sum(self):
        return sum(self.data)

    def min(self):
        return min(self.data)

    def max(self):
        return max(self.data)

    def range(self):
        return self.max() - self.min()

    def mean(self):
        return round(sum(self.data) / len(self.data), 1)

    def median(self):
        s = sorted(self.data)
        n = len(s)
        mid = n // 2
        return s[mid] if n % 2 != 0 else (s[mid - 1] + s[mid]) / 2

    def mode(self):
        counts = Counter(self.data)
        max_count = max(counts.values())
        mode_val = min(k for k, v in counts.items() if v == max_count)
        return {"mode": mode_val, "count": max_count}

    def var(self):
        m = self.mean()
        return round(
            sum((x - m) ** 2 for x in self.data) / len(self.data), 2
        )

    def std(self):
        return round(math.sqrt(self.var()), 2)

    def freq_dist(self):
        counts = Counter(self.data)
        return sorted(
            [(count, val) for val, count in counts.items()], reverse=True
        )

ages = [
    31, 26, 34, 37, 27, 26, 32, 32, 26, 27,
    27, 24, 32, 33, 27, 25, 26, 38, 37, 31,
    34, 24, 33, 29, 26,
]
s = Statistics(ages)
print('Count:', s.count())
print('Sum: ', s.sum())
print('Min: ', s.min())
print('Max: ', s.max())
print('Range: ', s.range())
print('Mean: ', s.mean())
print('Median: ', s.median())
print('Mode: ', s.mode())
print('Variance: ', s.var())
print('Standard Deviation: ', s.std())
print('Frequency Distribution: ', s.freq_dist())

# Level 2

class PersonAccount:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.incomes = []
        self.expenses = []

    def add_income(self, amount, description):
        self.incomes.append({"amount": amount, "description": description})

    def add_expense(self, amount, description):
        self.expenses.append({"amount": amount, "description": description})

    def total_income(self):
        return sum(entry["amount"] for entry in self.incomes)

    def total_expense(self):
        return sum(entry["amount"] for entry in self.expenses)

    def account_balance(self):
        return self.total_income() - self.total_expense()

    def account_info(self):
        print(f"\n=== Account: {self.firstname} {self.lastname} ===")
        print("Incomes:")
        for entry in self.incomes:
            print(f"  + £{entry['amount']:>8,.2f}  — {entry['description']}")
        print("Expenses:")
        for entry in self.expenses:
            print(f"  - £{entry['amount']:>8,.2f}  — {entry['description']}")
        print(f"{'Total Income:':>20}  £{self.total_income():,.2f}")
        print(f"{'Total Expenses:':>20}  £{self.total_expense():,.2f}")
        balance = self.account_balance()
        sign = "+" if balance >= 0 else ""
        print(f"{'Balance:':>20}  {sign}£{balance:,.2f}")

account = PersonAccount("Yash", "Sewpaul")
account.add_income(5000, "Monthly salary")
account.add_income(500, "Freelance work")
account.add_income(120, "Interest")
account.add_expense(1200, "Rent")
account.add_expense(300, "Groceries")
account.add_expense(80, "Utilities")
account.add_expense(60, "Subscriptions")
account.account_info()
