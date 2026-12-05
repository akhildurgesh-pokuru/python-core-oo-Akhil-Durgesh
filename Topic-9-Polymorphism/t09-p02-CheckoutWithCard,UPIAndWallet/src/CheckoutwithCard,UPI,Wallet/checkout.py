
class CardPayment:
    def __init__(self, card_number):
        self.card_number = card_number

    def pay(self, amount):
        fee = amount * 0.02
        return (
            f"Card ****{self.card_number[-4:]} charged "
            f"{amount:.2f} (fee {fee:.2f})"
        )


class UpiPayment:
    def __init__(self, upi_id):
        self.upi_id = upi_id

    def pay(self, amount):
        return (
            f"UPI {self.upi_id} paid "
            f"{amount:.2f} (fee 0.00)"
        )


class WalletPayment:
    def __init__(self, balance):
        self.balance = balance

    def pay(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")

        if amount > self.balance:
            raise ValueError("Insufficient wallet balance")

        self.balance -= amount

        return (
            f"Wallet debited {amount:.2f} "
            f"(balance left {self.balance:.2f})"
        )


def checkout(methods, amount):
    return [method.pay(amount) for method in methods]


# Main Program
methods = [
    CardPayment('1234'),
    UpiPayment('asha@upi'),
    WalletPayment(balance=700)
]

print(checkout(methods, 500))
