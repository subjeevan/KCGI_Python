# Exercise 5 – Bank account (ex05.py)
# created class and 3 menthods
class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough money.")
        else:
            self.balance -= amount

# Ask for the owner's name and create an account.
name = input("Owner name: ")
account1 = BankAccount(name)

# Deposit money.
dep = int(input("Deposit (yen): "))
account1.deposit(dep)
print(f"Balance: {account1.balance} yen")

# Withdraw money two times.
for i in range(2):
    amount = int(input("Withdraw (yen): "))
    account1.withdraw(amount)
    print(f"Balance: {account1.balance} yen")
