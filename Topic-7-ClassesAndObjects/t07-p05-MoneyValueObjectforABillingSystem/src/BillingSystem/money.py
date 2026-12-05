
from decimal import Decimal
from dataclasses import dataclass


class CurrencyMismatchError(Exception):
    pass


@dataclass(frozen=True)
class Money:
    amount: Decimal
    currency: str

    def __post_init__(self):
        if not isinstance(self.amount, Decimal):
            raise TypeError("Amount must be a Decimal")

        if not self.currency:
            raise ValueError("Currency cannot be empty")

    def check_currency(self, other):
        if self.currency != other.currency:
            raise CurrencyMismatchError(
                f"cannot add {other.currency} to {self.currency}"
            )

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self.check_currency(other)

        return Money(self.amount + other.amount, self.currency)

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self.check_currency(other)

        return Money(self.amount - other.amount, self.currency)

    def __mul__(self, number):
        if not isinstance(number, int) or isinstance(number, bool):
            return NotImplemented

        return Money(self.amount * number, self.currency)

    def __rmul__(self, number):
        return self.__mul__(number)

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self.check_currency(other)

        return self.amount < other.amount

    def __repr__(self):
        return f"Money({self.amount}, '{self.currency}')"


# Main Program
a = Money(Decimal('100.00'), 'INR')
b = Money(Decimal('50.50'), 'INR')

print(a + b)
print(a * 3)

print(sorted([a, b]))

try:
    usd = Money(Decimal('1'), 'USD')
    print(usd + a)

except CurrencyMismatchError as e:
    print(f"CurrencyMismatchError: {e}")
