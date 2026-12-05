
class Cart:
    TAX_RATE = 0.18

    def __init__(self):
        self.items = []

    def add_item(self, name, price, qty):
        if price < 0 or qty <= 0:
            raise ValueError("Invalid price or quantity")

        self.items.append((name, price, qty))

    @classmethod
    def from_items(cls, items):
        cart = cls()

        for name, price, qty in items:
            cart.add_item(name, price, qty)

        return cart

    @staticmethod
    def format_money(value):
        return f"Rs. {value:.2f}"

    @property
    def subtotal(self):
        return sum(price * qty for name, price, qty in self.items)

    @property
    def tax(self):
        return self.subtotal * Cart.TAX_RATE

    @property
    def total(self):
        return self.subtotal + self.tax


# Main Program
cart = Cart.from_items([
    ('Pen', 10, 5),
    ('Notebook', 50, 2)
])

print(cart.subtotal, cart.tax, cart.total)
