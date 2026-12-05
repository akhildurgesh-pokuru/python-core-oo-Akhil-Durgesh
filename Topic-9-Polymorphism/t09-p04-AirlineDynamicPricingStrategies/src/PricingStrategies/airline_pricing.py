
from abc import ABC, abstractmethod


class PricingStrategy(ABC):
    @abstractmethod
    def apply(self, price, context):
        pass


class LastMinute(PricingStrategy):
    def apply(self, price, context):
        if context['days_to_departure'] <= 7:
            return price * 1.40

        return price


class EarlyBird(PricingStrategy):
    def apply(self, price, context):
        if context['days_to_departure'] > 60:
            return price * 0.85

        return price


class Loyalty(PricingStrategy):
    def apply(self, price, context):
        if context.get('tier') == 'Gold':
            return price * 0.95

        return price


def price(base, context, strategies):
    current_price = base

    for strategy in strategies:
        current_price = strategy.apply(
            current_price, context
        )

    return current_price


# Main Program
context = {
    'days_to_departure': 3,
    'tier': 'Gold'
}

strategies = [
    EarlyBird(),
    LastMinute(),
    Loyalty()
]

print(price(5000, context, strategies))
