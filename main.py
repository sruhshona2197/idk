class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            return "Yetarli mablag‘ yo‘q"

    def show_balance(self):
        return f"{self.owner} balans: {self.balance}$"


acc = BankAccount("Ali", 1000)

acc.deposit(500)
print(acc.show_balance())  

print(acc.withdraw(2000))
acc.withdraw(300)
print(acc.show_balance())
