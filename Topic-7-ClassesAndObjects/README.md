# Python OOPS

A collection of Python Object-Oriented Programming (OOP) exercises based on real-world industry scenarios. These problems cover classes, objects, constructors, methods, decorators, properties, custom exceptions, operator overloading and immutability.

---

## Table of Contents

- [7.1 Account Management System](#71-account-management-system)
- [7.2 Employee Class – str vs repr](#72-employee-class--str-vs-repr)
- [7.3 Shopping Cart with Shared Tax Configuration](#73-shopping-cart-with-shared-tax-configuration)
- [7.4 Parking Lot Management](#74-parking-lot-management)
- [7.5 Money Value Object for a Billing System](#75-money-value-object-for-a-billing-system)

---

## 7.1 Account Management System

### Problem Statement
Create an `Account` class with owner, balance, deposit() and withdraw() methods.

The system must reject non-positive amounts and prevent withdrawals exceeding the available balance using `ValueError`.

### Features
- Create a bank account.
- Store account owner and balance.
- Deposit money.
- Withdraw money.
- Validate transaction amounts.
- Prevent overdrafts.

### Concepts Used
- Classes and Objects
- Constructor (`__init__`)
- Instance Variables
- Methods
- Conditional Statements
- Exception Handling
- ValueError

### Sample Input
```python
acc = Account('Asha', 1000)

acc.deposit(500)
acc.withdraw(200)

print(acc.balance)

acc.withdraw(5000)
```

### Sample Output
```text
1300
ValueError: Insufficient balance
```

### Expected Result
The final balance after depositing 500 and withdrawing 200 is 1300. An attempt to withdraw 5000 raises a ValueError.

---

## 7.2 Employee Class – str vs repr

### Problem Statement
Create an `Employee` class with employee ID, name, department and salary.

Implement:
- `__str__()` for human-readable output.
- `__repr__()` for developer-friendly output.

### Features
- Store employee details.
- Display employee information.
- Provide debugging-friendly representation.

### Concepts Used
- Classes and Objects
- Constructor (`__init__`)
- Instance Variables
- `__str__()`
- `__repr__()`

### Sample Input
```python
e = Employee(101, 'Asha', 'Engineering', 80000)

print(e)
print(repr(e))
```

### Sample Output
```text
Asha (101) - Engineering
Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)
```

### Expected Result
`__str__()` displays information in a simple format for users, while `__repr__()` provides detailed information useful for developers during debugging.

---

## 7.3 Shopping Cart with Shared Tax Configuration

### Problem Statement
Create a shopping cart that calculates subtotal, GST tax and final total.

The GST rate is shared by all carts using a class attribute `TAX_RATE = 0.18`.

### Features
- Add products to the cart.
- Store product name, price and quantity.
- Calculate subtotal.
- Calculate GST tax.
- Calculate final total.
- Create carts using a class method.
- Format money using a static method.

### Concepts Used
- Classes and Objects
- Class Attributes
- Instance Attributes
- `@classmethod`
- `@staticmethod`
- `@property`
- Lists and Tuples
- Exception Handling

### Sample Input
```python
cart = Cart.from_items([
    ('Pen', 10, 5),
    ('Notebook', 50, 2)
])

print(cart.subtotal, cart.tax, cart.total)
```

### Sample Output
```text
150 27.0 177.0
```

### Expected Result
- Subtotal = Rs. 150
- GST (18%) = Rs. 27
- Total = Rs. 177

### Important Notes
- `TAX_RATE` is a class attribute shared by all carts.
- `@classmethod` creates a cart from existing items.
- `@staticmethod` formats money without accessing object data.
- `@property` calculates values when accessed.

---

## 7.4 Parking Lot Management

### Problem Statement
Create a parking lot management system that manages parking slots and vehicle tickets.

The parking charge is Rs. 30 per hour.

### Features
- Set parking lot capacity.
- Park vehicles using their number plates.
- Generate unique ticket IDs.
- Prevent parking when all slots are occupied.
- Calculate parking fees when vehicles leave.
- Track available parking slots.
- Handle invalid tickets using custom exceptions.

### Concepts Used
- Classes and Objects
- Constructors
- Dictionaries
- Custom Exceptions
- `@property`
- Encapsulation
- State Management

### Custom Exceptions
1. `LotFullError`: Raised when no parking slots are available.
2. `InvalidTicketError`: Raised when an unknown ticket is used.

### Sample Input
```python
lot = ParkingLot(2)

lot.park('TN01AB1234')
lot.park('TN02CD5678')
lot.park('TN03EF9999')

lot.leave(1, hours=3)

print(lot.available_slots)
```

### Sample Output
```text
1
2
LotFullError: No free slots
90
1
```

### Expected Result
- First vehicle gets ticket ID 1.
- Second vehicle gets ticket ID 2.
- Third vehicle is rejected because the parking lot is full.
- First vehicle pays Rs. 90 for 3 hours.
- One parking slot becomes available.

### Important Notes
- Ticket IDs increase automatically.
- The `available_slots` property is read-only.
- Parking fee = Number of hours × Rs. 30.

---

## 7.5 Money Value Object for a Billing System

### Problem Statement
Create a `Money` class that safely handles monetary values using Python's Decimal module and currency codes.

Different currencies must not be added or compared.

### Features
- Store amount and currency.
- Add money values.
- Subtract money values.
- Multiply money by an integer.
- Compare money values.
- Sort money objects.
- Use money objects in sets and dictionary keys.
- Prevent modification after object creation.
- Reject operations involving different currencies.

### Concepts Used
- Classes and Objects
- Decimal Module
- Operator Overloading
- `__add__()`
- `__sub__()`
- `__mul__()`
- `__eq__()`
- `__lt__()`
- `__hash__()`
- `__repr__()`
- Frozen Dataclasses
- Custom Exceptions

### Custom Exception
`CurrencyMismatchError` is raised when operations involve different currencies.

### Sample Input
```python
from decimal import Decimal

a = Money(Decimal('100.00'), 'INR')
b = Money(Decimal('50.50'), 'INR')

print(a + b)
print(a * 3)
print(sorted([a, b]))

usd = Money(Decimal('1'), 'USD')
print(usd + a)
```

### Sample Output
```text
Money(150.50, 'INR')
Money(300.00, 'INR')
[Money(50.50, 'INR'), Money(100.00, 'INR')]
CurrencyMismatchError: cannot add USD to INR
```

### Expected Result
- Adding INR 100.00 and INR 50.50 gives INR 150.50.
- Multiplying INR 100.00 by 3 gives INR 300.00.
- Money objects can be sorted.
- Adding USD and INR raises CurrencyMismatchError.

### Important Notes
- `Decimal` is used instead of float to avoid floating-point precision problems in financial calculations.
- The frozen dataclass makes objects immutable.
- `__add__` handles the + operator.
- `__sub__` handles the - operator.
- `__mul__` handles the * operator.
- `__lt__` handles the < operator.
- `__eq__` and `__hash__` are automatically generated by the frozen dataclass.
- `__repr__` provides developer-friendly output.

---

## Overall Python Concepts Covered

| Problem | Main Concepts |
|---|---|
| 7.1 Account | Classes, Objects, Methods, ValueError |
| 7.2 Employee | `__str__`, `__repr__` |
| 7.3 Shopping Cart | Class Attributes, Class Methods, Static Methods, Properties |
| 7.4 Parking Lot | Custom Exceptions, Encapsulation, State Management |
| 7.5 Money | Operator Overloading, Decimal, Immutability, Hashing |

---

## Project Folder Structure

```text
Python-OOP/
│
├── 7.1-Account/
│   ├── account.py
│   └── README.md
│
├── 7.2-Employee/
│   ├── employee.py
│   └── README.md
│
├── 7.3-Shopping-Cart/
│   ├── shopping_cart.py
│   └── README.md
│
├── 7.4-Parking-Lot/
│   ├── parking_lot.py
│   └── README.md
│
├── 7.5-Money/
│   ├── money.py
│   └── README.md
│
└── README.md
```

---

## Requirements

- Python 3.10 or above
- No external libraries required for these exercises.

## How to Run

Open the terminal in the respective problem folder and execute:

```bash
python account.py
```

Replace `account.py` with the corresponding Python filename for other problems.

---

## Learning Outcome

After completing these five exercises, you will understand how Python OOP concepts are used in practical applications such as:

- Banking and account management systems.
- Employee management systems.
- E-commerce shopping carts.
- Parking management systems.
- Financial and billing applications.

**Goal:** Learn to write reusable, maintainable and industry-oriented Python code using Object-Oriented Programming.
