
# Money Value Object for a Billing System

## Problem Statement
Create a Money class that safely handles monetary values
using Decimal and currency codes.

Different currencies must not be added or compared.

## Features
- Store amount and currency.
- Add money values.
- Subtract money values.
- Multiply money by an integer.
- Compare money values.
- Sort money objects.
- Use money objects in sets and dictionary keys.
- Prevent modification after object creation.
- Reject operations involving different currencies.

## Concepts Used
- Classes and Objects
- Decimal Module
- Operator Overloading
- __add__()
- __sub__()
- __mul__()
- __eq__()
- __lt__()
- __hash__()
- __repr__()
- Frozen Dataclasses
- Custom Exceptions

## Custom Exception
CurrencyMismatchError is raised when operations
involve different currencies.

## How to Run
Save the code as money.py.

Run:
```bash
python money.py
```

## Sample Input
```python
a = Money(Decimal('100.00'), 'INR')
b = Money(Decimal('50.50'), 'INR')

print(a + b)
print(a * 3)
print(sorted([a, b]))

Money(Decimal('1'), 'USD') + a
```

## Sample Output
```text
Money(150.50, 'INR')
Money(300.00, 'INR')
[Money(50.50, 'INR'), Money(100.00, 'INR')]
CurrencyMismatchError: cannot add USD to INR
```

## Expected Result
- Adding INR 100.00 and INR 50.50 gives INR 150.50.
- Multiplying INR 100.00 by 3 gives INR 300.00.
- Money objects can be sorted.
- Adding USD and INR raises CurrencyMismatchError.

## Important Notes
Decimal is used instead of float to avoid floating-point
precision problems in financial calculations.

The frozen dataclass makes objects immutable.

__add__ handles the + operator.

__sub__ handles the - operator.

__mul__ handles the * operator.

__lt__ handles the < operator.

__eq__ and __hash__ are automatically generated
by the frozen dataclass.

__repr__ provides developer-friendly output.
