
# Airline Dynamic Pricing System

## Problem Statement
Create an airline pricing system that adjusts ticket
prices using different pricing strategies.

Strategies:
- LastMinute: Adds 40% when departure is within 7 days.
- EarlyBird: Gives 15% discount when departure is
  more than 60 days away.
- Loyalty: Gives Gold members a 5% discount.

## Features
- Calculate dynamic ticket prices.
- Apply last-minute surcharge.
- Apply early-bird discount.
- Apply loyalty discount.
- Apply multiple strategies in sequence.
- Add new pricing strategies independently.

## Concepts Used
- Polymorphism
- Strategy Design Pattern
- Abstract Base Classes
- Method Overriding
- Composition
- Open-Closed Principle

## Classes
1. PricingStrategy: Common strategy interface.
2. LastMinute: Last-minute surcharge.
3. EarlyBird: Early booking discount.
4. Loyalty: Customer loyalty discount.

## Sample Input
```python
price(
    5000,
    context={
        'days_to_departure': 3,
        'tier': 'Gold'
    },
    strategies=[
        EarlyBird(),
        LastMinute(),
        Loyalty()
    ]
)
```

## Sample Output
```text
6650.0
```

## Calculation
Base price = Rs. 5,000

EarlyBird = Skipped because departure is within 3 days.

LastMinute = 5,000 × 1.40 = Rs. 7,000

Loyalty = 7,000 × 0.95 = Rs. 6,650

Final price = Rs. 6,650

## Expected Result
Pricing strategies are applied in the given order.

Each strategy independently decides whether
its pricing rule applies.

## Important Note
The Strategy Pattern allows pricing rules to be
added or removed without modifying the main
price() function.
