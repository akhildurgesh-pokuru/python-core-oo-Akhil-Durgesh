# 11.1 ATM Withdrawal Flow

## Objective
Create a safe ATM withdrawal function using `try`, `except`, and `else`.

## Problem Description
An ATM should handle invalid user input and insufficient funds without crashing.

## Concepts Used
- `try`
- `except`
- `else`
- `ValueError`
- Conditional statements

## Implementation
The `atm_withdraw(balance, user_input)` function:
1. Converts the entered amount into a number.
2. Handles non-numeric input using `except ValueError`.
3. Uses `else` when conversion succeeds.
4. Checks whether the amount is positive and within the available balance.
5. Deducts the amount only when the withdrawal is valid.

## Sample Input

```python
atm_withdraw(2000, '500')
atm_withdraw(2000, 'abc')
atm_withdraw(2000, '2500')
```

## Sample Output

```text
Dispensed 500. Balance: 1500
Please enter a valid number
Insufficient funds. Balance: 2000
```

## How to Run

```bash
python atm_withdrawal.py
```

## Learning Outcome
Learned how to catch specific exceptions and use `try`, `except`, and `else` to handle invalid input safely.