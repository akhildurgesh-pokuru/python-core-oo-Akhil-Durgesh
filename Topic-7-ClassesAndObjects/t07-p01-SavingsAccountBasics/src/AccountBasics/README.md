
# Account Management System

## Problem Statement
Create a Python class named Account that manages a bank account with:
- Owner name
- Account balance
- Deposit money
- Withdraw money

## Features
1. Create an account with owner name and initial balance.
2. Deposit money into the account.
3. Withdraw money from the account.
4. Reject zero or negative deposit amounts.
5. Reject zero or negative withdrawal amounts.
6. Prevent withdrawals exceeding the available balance.
7. Raise ValueError for invalid transactions.

## Python Concepts Used
- Classes and Objects
- Constructors (__init__)
- Instance Variables
- Methods
- Conditional Statements
- Exception Handling
- ValueError

## How to Run

1. Install Python.
2. Save the code as account.py.
3. Open the terminal.
4. Run:

```bash
python account.py
```

## Sample Input

```python
acc = Account('Asha', 1000)

acc.deposit(500)
acc.withdraw(200)

print(acc.balance)

acc.withdraw(5000)
```

## Sample Output

```text
1300
ValueError: Insufficient balance
```

## Expected Result
The account balance becomes 1300 after depositing 500
and withdrawing 200.

An attempt to withdraw 5000 raises a ValueError
because the account has insufficient balance.
