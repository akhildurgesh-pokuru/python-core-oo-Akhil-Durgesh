
# Payroll Management System

## Problem Statement
Create an Employee base class with name and base salary.

Create Engineer and Manager subclasses with different
salary calculation methods.

## Features
- Store employee details.
- Calculate engineer performance bonus.
- Calculate manager team allowance.
- Reuse parent class constructor.
- Extend parent class behavior.

## Concepts Used
- Inheritance
- super().__init__()
- Method Overriding
- Parent Class
- Child Classes

## Sample Input
```python
Engineer('Asha', 80000, bonus_pct=10).monthly_pay()

Manager('Ravi', 100000, team_size=5).monthly_pay()
```

## Sample Output
```text
88000.0
110000
```

## Calculation
Engineer:
Base salary = Rs. 80,000
Bonus = 10% of 80,000 = Rs. 8,000
Monthly pay = Rs. 88,000

Manager:
Base salary = Rs. 1,00,000
Team allowance = 5 × 2,000 = Rs. 10,000
Monthly pay = Rs. 1,10,000

## Expected Result
Both employees share common employee details,
but their salary calculations are different.
