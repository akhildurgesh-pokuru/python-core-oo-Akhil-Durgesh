
# Multi-Country Tax Calculator

## Problem Statement
Create a tax calculation system for a global SaaS company.

Supported regions:
- India: 18% GST.
- UAE: 5% VAT.
- California, USA: 7.25% sales tax.

Use the Money class from Topic 7.5 to represent
monetary values.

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
1. TaxPolicy: Common tax policy interface.
2. IndiaTax: Calculates 18% GST.
3. UAE_Tax: Calculates 5% VAT.
4. CaliforniaTax: Calculates 7.25% sales tax.

## Custom Exception
UnknownRegionError is raised when an unsupported
region is requested.

## Sample Input
```python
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

Unknown regions raise UnknownRegionError.

## Important Note
The @register decorator automatically adds each
tax policy to the registry.

The tax_for() function selects the correct policy
using the region code.

New countries can be added by creating a new
tax policy and registering its region.
