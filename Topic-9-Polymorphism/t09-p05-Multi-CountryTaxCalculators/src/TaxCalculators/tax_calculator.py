
from decimal import Decimal
from money import Money


class UnknownRegionError(Exception):
    pass


tax_registry = {}


def register(region):
    def decorator(cls):
        tax_registry[region] = cls
        return cls

    return decorator


class TaxPolicy:
    def calculate_tax(self, amount):
        raise NotImplementedError


@register('IN')
class IndiaTax(TaxPolicy):
    def calculate_tax(self, amount):
        return Money(
            (amount.amount * Decimal('0.18')).quantize(
                Decimal('0.01')
            ),
            amount.currency
        )


@register('AE')
class UAE_Tax(TaxPolicy):
    def calculate_tax(self, amount):
        return Money(
            (amount.amount * Decimal('0.05')).quantize(
                Decimal('0.01')
            ),
            amount.currency
        )


@register('US-CA')
class CaliforniaTax(TaxPolicy):
    def calculate_tax(self, amount):
        return Money(
            (amount.amount * Decimal('0.0725')).quantize(
                Decimal('0.01')
            ),
            amount.currency
        )


def tax_for(region, amount):
    if region not in tax_registry:
        raise UnknownRegionError(
            f"Unknown region: {region}"
        )

    policy = tax_registry[region]()

    return policy.calculate_tax(amount)


# Main Program
a = Money(Decimal('1000'), 'INR')
b = Money(Decimal('1000'), 'AED')
c = Money(Decimal('1000'), 'USD')

print(tax_for('IN', a))
print(tax_for('AE', b))
print(tax_for('US-CA', c))

try:
    tax_for('UK', a)
except UnknownRegionError as e:
    print(f"UnknownRegionError: {e}")
