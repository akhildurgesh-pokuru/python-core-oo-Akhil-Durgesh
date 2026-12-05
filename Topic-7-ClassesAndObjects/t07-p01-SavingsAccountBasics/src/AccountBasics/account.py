
class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount


# Main Program
acc = Account('Asha', 1000)

acc.deposit(500)
acc.withdraw(200)

print(acc.balance)

try:
    acc.withdraw(5000)
except ValueError as e:
    print(f"ValueError: {e}")
