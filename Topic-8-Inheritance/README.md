# Topic 8: Inheritance – Python OOP

A collection of Python Object-Oriented Programming exercises focused on inheritance, code reusability, method overriding, multiple inheritance, mixins, composition and design patterns.

These exercises are based on real-world industry scenarios.

---

## Table of Contents

- [8.1 Vehicle Rental Pricing](#81-vehicle-rental-pricing)
- [8.2 Payroll for Engineers and Managers](#82-payroll-for-engineers-and-managers)
- [8.3 Audit, Timestamp and Soft-Delete Mixins](#83-audit-timestamp-and-soft-delete-mixins)
- [8.4 Alerts Using Inheritance and Composition](#84-alerts-using-inheritance-and-composition)
- [8.5 Insurance Premium Engine](#85-insurance-premium-engine)
- [Overall Concepts Covered](#overall-concepts-covered)
- [Project Structure](#project-folder-structure)
- [Requirements](#requirements)
- [How to Run](#how-to-run)

---

# 8.1 Vehicle Rental Pricing – Easy

## Problem Statement

Create a base class `Vehicle` with name, daily rate and a `rent_cost(days)` method.

Create two subclasses:

- `Car`: Adds mandatory insurance of Rs. 300 per day.
- `Bike`: Does not have insurance charges.

Car daily rate is Rs. 2,000 and bike daily rate is Rs. 500.

## Features

- Store vehicle name and daily rental rate.
- Calculate rental cost based on days.
- Add insurance charges for cars.
- Reuse parent class methods.
- Override methods when required.

## Concepts Used

- Inheritance
- Parent and Child Classes
- `super()`
- Method Overriding
- Constructors (`__init__`)

## Sample Input

```python
Car('Swift').rent_cost(3)
Bike('Splendor').rent_cost(3)
```

## Sample Output

```text
6900
1500
```

## Calculation

**Car:**

(2000 + 300) × 3 = Rs. 6,900

**Bike:**

500 × 3 = Rs. 1,500

## Expected Result

Car includes mandatory daily insurance charges, while a bike uses only its daily rental rate.

---

# 8.2 Payroll for Engineers and Managers – Intermediate

## Problem Statement

Create an `Employee` base class with name, base salary and a `monthly_pay()` method.

Create two subclasses:

- `Engineer`: Receives a performance bonus based on bonus percentage.
- `Manager`: Receives Rs. 2,000 allowance for each direct report.

Use `super().__init__()` to reuse the parent class constructor.

## Features

- Store employee details.
- Calculate engineer performance bonus.
- Calculate manager team allowance.
- Reuse parent class constructor.
- Extend parent class behavior.
- Override monthly salary calculation.

## Concepts Used

- Inheritance
- `super().__init__()`
- Method Overriding
- Parent Class
- Child Classes
- Code Reusability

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

**Engineer:**

Base salary = Rs. 80,000

Bonus = 10% of 80,000 = Rs. 8,000

Monthly pay = Rs. 88,000

**Manager:**

Base salary = Rs. 1,00,000

Team allowance = 5 × 2,000 = Rs. 10,000

Monthly pay = Rs. 1,10,000

## Expected Result

Both employees share common employee details, but their salary calculations are different.

---

# 8.3 Audit, Timestamp and Soft-Delete Mixins – Hard

## Problem Statement

Create reusable mixins for hospital invoices.

The invoice must support:

- Audit logging
- Timestamp processing
- Soft deletion
- Saving invoice data

Create an `Invoice` class that combines `AuditMixin`, `TimestampMixin`, `SoftDeleteMixin` and `Base`.

Each `save()` method must call `super().save()` to continue the execution chain.

## Features

- Audit every save operation.
- Record timestamp processing.
- Check soft-delete status.
- Persist invoice data.
- Display Method Resolution Order (MRO).
- Avoid duplicating common functionality.

## Concepts Used

- Multiple Inheritance
- Mixins
- Cooperative `super()`
- Method Resolution Order (MRO)
- Encapsulation

## Classes

1. `AuditMixin`: Records audit activity.
2. `TimestampMixin`: Handles timestamp activity.
3. `SoftDeleteMixin`: Handles soft deletion.
4. `Base`: Performs final persistence.
5. `Invoice`: Combines all mixins.

## Sample Input

```python
inv = Invoice(invoice_id=77)

inv.save()

print([c.__name__ for c in Invoice.__mro__])
print(inv.log)
```

## Sample Output

```text
['Invoice', 'AuditMixin', 'TimestampMixin', 'SoftDeleteMixin', 'Base', 'object']

['audit:begin', 'timestamp:set', 'softdelete:check', 'base:persisted']
```

## Expected Result

The save operation follows this order:

1. Audit begins.
2. Timestamp processing runs.
3. Soft-delete check runs.
4. Base class persists the invoice.

Each mixin calls `super().save()` to continue the execution process.

## Important Note

MRO determines the order in which Python searches for methods in multiple inheritance.

This approach is commonly used in frameworks such as Django.

---

# 8.4 Alerts Using Inheritance and Composition – Hard

## Problem Statement

Create an alert system that supports different notification channels and priorities.

Channels:

- Email
- SMS
- Slack

Priorities:

- Urgent
- Normal

First implement the system using inheritance with at least six classes. Then refactor it using composition.

Both implementations should produce the same alert messages.

## Version 1: Inheritance Approach

Create separate classes for different alert combinations.

Example classes:

- `Alert`
- `EmailAlert`
- `SmsAlert`
- `SlackAlert`
- `UrgentEmailAlert`
- `UrgentSmsAlert`
- `UrgentSlackAlert`
- `NormalEmailAlert`

## Version 2: Composition Approach

Create independent channel and priority objects.

**Channel Classes:**

- `SmsChannel`
- `EmailChannel`

**Priority Classes:**

- `Urgent`
- `Normal`

**Main Class:**

- `AlertComposition`

## Features

- Send SMS alerts.
- Send email alerts.
- Support urgent and normal priorities.
- Combine channels and priorities independently.
- Reduce unnecessary class creation.
- Make the system easier to extend.

## Concepts Used

- Inheritance
- Composition
- Method Overriding
- Object Composition
- Code Reusability
- Software Design Principles

## Sample Input

```python
AlertComposition(
    channel=SmsChannel(),
    priority=Urgent()
).send('Disk full')

AlertComposition(
    channel=EmailChannel(),
    priority=Normal()
).send('Weekly report')
```

## Sample Output

```text
SMS[URGENT]: Disk full
EMAIL[NORMAL]: Weekly report
```

## Expected Result

Both inheritance and composition implementations produce the same alert messages.

## Trade-off

**Inheritance:**

- Easy to understand for simple class hierarchies.
- Creates many subclasses when combinations increase.
- Can become difficult to maintain.

**Composition:**

- Combines independent objects.
- Reduces the number of classes.
- Makes it easy to add new channels and priorities.
- More flexible and reusable.

## Conclusion

Prefer composition when different features need to be combined independently.

This avoids class explosion and makes the application easier to maintain.

---

# 8.5 Insurance Premium Engine with Template Method – Hard

## Problem Statement

Create an insurance premium calculation system for health and motor insurance.

Both policies follow the same premium calculation workflow:

1. Calculate base premium.
2. Calculate risk loading.
3. Calculate discounts.
4. Calculate final premium.

Create an abstract `Policy` class with a concrete `premium()` method.

Implement two subclasses:

**HealthPolicy:**

- Base premium = 1% of sum insured.
- Age 40 and above = 20% additional loading on base premium.
- Smoker = 30% additional loading on base premium.

**MotorPolicy:**

- Base premium = 3% of vehicle IDV.
- Deduct the applicable No Claim Bonus (NCB) percentage.

## Features

- Calculate base premium.
- Calculate additional risk loading.
- Calculate applicable discounts.
- Calculate final insurance premium.
- Support health insurance.
- Support motor insurance.
- Reuse the common premium workflow.

## Concepts Used

- Inheritance
- Abstract Classes
- Abstract Methods
- Template Method Design Pattern
- Method Overriding
- Code Reusability

## Classes

**Policy**

Base abstract class that defines the common premium workflow.

**HealthPolicy**

Calculates health insurance premium based on age, sum insured and smoking status.

**MotorPolicy**

Calculates motor insurance premium based on vehicle IDV and NCB percentage.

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

**Final premium = Rs. 7,500**

### Motor Insurance

Base premium = 3% of 6,00,000 = Rs. 18,000

NCB discount = 20% of 18,000 = Rs. 3,600

Final premium = 18,000 - 3,600

**Final premium = Rs. 14,400**

## Expected Result

Both insurance policies use the same `premium()` workflow but implement their own calculation methods.

## Important Note

The Template Method pattern defines a fixed workflow in the parent class.

Child classes implement the individual calculation steps.

This avoids duplicating the complete premium calculation logic in every insurance policy.

---

# Overall Concepts Covered

| Problem | Main Python Concepts |
|---|---|
| 8.1 Vehicle Rental | Basic Inheritance, `super()`, Method Overriding |
| 8.2 Payroll | Extending Parent Methods, Constructor Reuse |
| 8.3 Hospital Invoice | Mixins, Multiple Inheritance, MRO |
| 8.4 Alert System | Composition vs Inheritance |
| 8.5 Insurance | Abstract Classes, Template Method Pattern |

---

# Project Folder Structure

```text
Python-OOP/
│
└── Topic-8-Inheritance/
    │
    ├── 8.1-Vehicle-Rental/
    │   └── vehicle.py
    │
    ├── 8.2-Payroll/
    │   └── payroll.py
    │
    ├── 8.3-Hospital-Invoice/
    │   └── hospital_invoice.py
    │
    ├── 8.4-Alert-System/
    │   └── alerts.py
    │
    ├── 8.5-Insurance/
    │   └── insurance.py
    │
    └── README.md
```

---

# Requirements

- Python 3.10 or above.
- No external libraries required.
- Basic understanding of Python classes and objects.

# How to Run

Open the terminal in the respective problem folder and execute:

```bash
python vehicle.py
```

For other problems, replace the filename:

```bash
python payroll.py
python hospital_invoice.py
python alerts.py
python insurance.py
```

---

# Learning Outcomes

After completing these five exercises, you will understand:

1. How inheritance helps reuse existing code.
2. How `super()` calls parent class methods.
3. How method overriding changes inherited behavior.
4. How multiple inheritance and mixins work.
5. How Python's Method Resolution Order (MRO) determines execution order.
6. Why composition is sometimes better than inheritance.
7. How abstract classes define common workflows.
8. How the Template Method design pattern is used in real-world applications.

**Goal:** Learn to build reusable, maintainable and extensible Python applications using inheritance and object-oriented design principles.
