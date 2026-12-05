
# Insurance Premium Engine

## Problem Statement
Create an insurance premium calculation system
for health and motor insurance.

Both policies follow the same premium calculation workflow,
but each policy has different calculation rules.

## Features
- Calculate base premium.
- Calculate additional risk loading.
- Calculate applicable discounts.
- Calculate final insurance premium.
- Support health insurance.
- Support motor insurance.

## Concepts Used
- Inheritance
- Abstract Classes
- Abstract Methods
- Template Method Design Pattern
- Method Overriding
- Code Reusability

## Classes

### Policy
Base abstract class that defines the common premium workflow.

### HealthPolicy
Calculates health insurance premium based on:
- 1% of sum insured.
- 20% additional loading for age 40 and above.
- 30% additional loading for smokers.

### MotorPolicy
Calculates motor insurance premium based on:
- 3% of vehicle IDV.
- Deduction based on No Claim Bonus (NCB).

## Sample Input
```python
HealthPolicy(
    age=45,
    sum_insured=500000,
    smoker=True
).premium()

MotorPolicy(
    idv=600000,
    ncb_pct=20
).premium()
```

## Sample Output
```text
7500.0
14400.0
```

## Calculation

### Health Insurance

Base premium = 1% of 5,00,000 = Rs. 5,000

Age loading = 20% of 5,000 = Rs. 1,000

Smoker loading = 30% of 5,000 = Rs. 1,500

Final premium = 5,000 + 1,000 + 1,500

Final premium = Rs. 7,500

### Motor Insurance

Base premium = 3% of 6,00,000 = Rs. 18,000

NCB discount = 20% of 18,000 = Rs. 3,600

Final premium = 18,000 - 3,600

Final premium = Rs. 14,400

## Expected Result
Both insurance policies use the same premium()
workflow but implement their own calculation methods.

## Important Note
The Template Method pattern defines a fixed workflow
in the parent class.

Child classes implement the individual calculation steps.

This avoids duplicating the complete premium calculation
logic in every insurance policy.
