# Topic 9: Polymorphism – Python OOP

A collection of Python Object-Oriented Programming exercises focused on polymorphism, duck typing, abstract base classes, factory methods, strategy patterns and registries.

These exercises are based on real-world industry scenarios and demonstrate how polymorphism makes Python applications flexible, reusable and easier to maintain.

---

## Table of Contents

- [9.1 Flooring Cost Estimator](#91-flooring-cost-estimator)
- [9.2 Checkout with Card, UPI and Wallet](#92-checkout-with-card-upi-and-wallet)
- [9.3 Report Exporters Using ABC and Factory](#93-report-exporters-using-abc-and-factory)
- [9.4 Airline Dynamic Pricing Strategies](#94-airline-dynamic-pricing-strategies)
- [9.5 Multi-Country Tax Calculators](#95-multi-country-tax-calculators)
- [Overall Concepts Covered](#overall-concepts-covered)
- [Project Folder Structure](#project-folder-structure)
- [Requirements](#requirements)
- [How to Run](#how-to-run)

---

# 9.1 Flooring Cost Estimator – Easy

## Problem Statement

Create a `Shape` base class with an `area()` method.

Implement three subclasses:

- `Rectangle`
- `Circle`
- `Triangle`

Write an `estimate_cost(shapes, rate_per_sqm)` function that calculates the total area and flooring cost without checking the type of each shape.

## Features

- Calculate rectangle area.
- Calculate circle area.
- Calculate triangle area.
- Calculate total area.
- Estimate flooring cost.
- Support different shapes using one common interface.

## Concepts Used

- Polymorphism
- Inheritance
- Method Overriding
- Common Interface
- List Comprehension

## Sample Input

```python
shapes = [
    Rectangle(5, 4),
    Circle(2),
    Triangle(base=6, height=3)
]

estimate_cost(shapes, rate_per_sqm=50)
```

## Sample Output

```text
areas = [20.0, 12.57, 9.0]
total_area = 41.57
cost = 2078.32
```

## Calculation

Rectangle area = 5 × 4 = 20

Circle area = π × 2 × 2 = 12.57

Triangle area = (6 × 3) / 2 = 9

Total area = 20 + 12.56637 + 9 = 41.56637

Cost = 41.56637 × 50 = Rs. 2078.32

## Expected Result

Each shape provides its own `area()` implementation.

The `estimate_cost()` function works with every shape without checking its type.

---

# 9.2 Checkout with Card, UPI and Wallet – Intermediate

## Problem Statement

Create a checkout system supporting Card, UPI and Wallet payments.

Each payment method has its own fee and rules.

## Features

- Card payment with 2% fee.
- UPI payment without fees.
- Wallet payment with balance deduction.
- Check wallet balance.
- Support multiple payment methods.
- Use one common checkout function.

## Concepts Used

- Polymorphism
- Duck Typing
- Method Overriding
- List Comprehension
- Open-Closed Principle

## Classes

1. `CardPayment`: Processes card payments with a 2% fee.
2. `UpiPayment`: Processes UPI payments without additional fees.
3. `WalletPayment`: Deducts payment from available wallet balance.

## Sample Input

```python
methods = [
    CardPayment('1234'),
    UpiPayment('asha@upi'),
    WalletPayment(balance=700)
]

checkout(methods, 500)
```

## Sample Output

```text
[
'Card ****1234 charged 500.00 (fee 10.00)',
'UPI asha@upi paid 500.00 (fee 0.00)',
'Wallet debited 500.00 (balance left 200.00)'
]
```

## Expected Result

Card charges a 2% payment fee.

UPI charges no additional fee.

Wallet deducts the payment from its available balance.

## Important Note

Duck typing means Python checks whether an object supports the required method rather than checking its exact class.

Every payment object provides a `pay()` method.

The `checkout()` function works without checking the payment type.

---

# 9.3 Report Exporters Using ABC and Factory – Hard

## Problem Statement

Create a reporting system that exports data into CSV, JSON and HTML formats.

Use an abstract `Exporter` class and a factory function to select the required exporter.

## Features

- Export data into CSV.
- Export data into JSON.
- Export data into HTML.
- Select exporter using file extension.
- Reject unsupported formats.
- Prevent direct creation of abstract Exporter objects.

## Concepts Used

- Abstract Base Classes (ABC)
- Abstract Methods
- Inheritance
- Polymorphism
- Factory Pattern
- Dictionaries
- Exception Handling

## Classes

1. `Exporter`: Abstract base class.
2. `CsvExporter`: Exports CSV data.
3. `JsonExporter`: Exports JSON data.
4. `HtmlExporter`: Exports HTML data.

## Custom Exception

`UnsupportedFormatError` is raised when an unsupported file format is requested.

## Sample Input

```python
rows = [
    {'id': 1, 'name': 'Asha'},
    {'id': 2, 'name': 'Ravi'}
]

get_exporter('csv').export(rows)

get_exporter('json').export(rows)

get_exporter('pdf')
```

## Sample Output

```text
id,name
1,Asha
2,Ravi

[{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]

UnsupportedFormatError: 'pdf' is not supported. Use: csv, json, html
```

## Expected Result

The factory returns the correct exporter object based on the requested extension.

Unsupported formats raise an exception.

## Important Note

ABC prevents direct instantiation of `Exporter`.

The factory function creates the required exporter.

New export formats can be added without changing the existing client code.

---

# 9.4 Airline Dynamic Pricing Strategies – Hard

## Problem Statement

Create an airline pricing system that adjusts ticket prices using different pricing strategies.

Strategies:

- `LastMinute`: Adds 40% when departure is within 7 days.
- `EarlyBird`: Gives 15% discount when departure is more than 60 days away.
- `Loyalty`: Gives Gold members a 5% discount.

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

1. `PricingStrategy`: Common strategy interface.
2. `LastMinute`: Last-minute surcharge.
3. `EarlyBird`: Early booking discount.
4. `Loyalty`: Customer loyalty discount.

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

Each strategy independently decides whether its pricing rule applies.

## Important Note

The Strategy Pattern allows pricing rules to be added or removed without modifying the main `price()` function.

---

# 9.5 Multi-Country Tax Calculators – Hard

## Problem Statement

Create a tax calculation system for a global SaaS company.

Supported regions:

- India: 18% GST.
- UAE: 5% VAT.
- California, USA: 7.25% sales tax.

Use the `Money` class from Topic 7.5 to represent monetary values.

## Features

- Calculate Indian GST.
- Calculate UAE VAT.
- Calculate California sales tax.
- Register tax policies using a decorator.
- Select tax policy using region code.
- Support new countries without modifying existing policies.
- Reject unknown regions.

## Concepts Used

- Polymorphism
- Decorators
- Registry Pattern
- Inheritance
- Method Overriding
- Open-Closed Principle
- Decimal
- Code Reusability

## Classes

1. `TaxPolicy`: Common tax policy interface.
2. `IndiaTax`: Calculates 18% GST.
3. `UAE_Tax`: Calculates 5% VAT.
4. `CaliforniaTax`: Calculates 7.25% sales tax.

## Custom Exception

`UnknownRegionError` is raised when an unsupported region is requested.

## Sample Input

```python
from decimal import Decimal

tax_for('IN', Money(Decimal('1000'), 'INR'))

tax_for('AE', Money(Decimal('1000'), 'AED'))

tax_for('US-CA', Money(Decimal('1000'), 'USD'))
```

## Sample Output

```text
Money(180.00, 'INR')
Money(50.00, 'AED')
Money(72.50, 'USD')
```

## Expected Result

India tax = 18% of 1000 = 180 INR.

UAE tax = 5% of 1000 = 50 AED.

California tax = 7.25% of 1000 = 72.50 USD.

Unknown regions raise `UnknownRegionError`.

## Important Note

The `@register` decorator automatically adds each tax policy to the registry.

The `tax_for()` function selects the correct policy using the region code.

New countries can be added by creating a new tax policy and registering its region.

---

# Overall Concepts Covered

| Problem | Main Python Concepts |
|---|---|
| 9.1 Flooring Cost | Polymorphism, Inheritance, Method Overriding |
| 9.2 Checkout | Duck Typing, Open-Closed Principle |
| 9.3 Report Exporters | ABC, Abstract Methods, Factory Pattern |
| 9.4 Airline Pricing | Strategy Pattern, Composition |
| 9.5 Tax Calculator | Decorators, Registry Pattern, Polymorphism |

---

# Project Folder Structure

```text
Python-OOP/
│
└── Topic-9-Polymorphism/
    │
    ├── 9.1-Flooring-Cost/
    │   └── flooring.py
    │
    ├── 9.2-Checkout-System/
    │   └── checkout.py
    │
    ├── 9.3-Report-Exporters/
    │   └── exporters.py
    │
    ├── 9.4-Airline-Pricing/
    │   └── airline_pricing.py
    │
    ├── 9.5-Tax-Calculator/
    │   └── tax_calculator.py
    │
    └── README.md
```

**Dependency:** The 9.5 Tax Calculator also requires the `money.py` module from Topic 7.5. Keep that module available in the Python import path.

---

# Requirements

- Python 3.10 or above.
- No external libraries required for Problems 9.1 to 9.4.
- Problem 9.5 reuses the `Money` class from Topic 7.5.
- Basic understanding of Python classes, inheritance and functions.

# How to Run

Open the terminal in the respective problem folder and execute:

```bash
python flooring.py
```

For other problems, replace the filename:

```bash
python checkout.py

python exporters.py

python airline_pricing.py

python tax_calculator.py
```

---

# Learning Outcomes

After completing these five exercises, you will understand:

1. How polymorphism allows different objects to use the same interface.
2. How duck typing works in Python.
3. How abstract base classes enforce common methods.
4. How factory methods select objects dynamically.
5. How the Strategy Pattern applies multiple business rules.
6. How decorators register classes automatically.
7. How the Open-Closed Principle makes applications easier to extend.
8. How to build reusable and maintainable Python applications.

**Goal:** Learn to develop flexible, extensible and industry-oriented Python applications using polymorphism and object-oriented design patterns.
