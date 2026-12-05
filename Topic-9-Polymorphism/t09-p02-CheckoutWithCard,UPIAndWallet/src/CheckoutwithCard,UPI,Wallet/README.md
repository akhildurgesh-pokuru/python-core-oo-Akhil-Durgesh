
# Checkout Payment System

## Problem Statement
Create a checkout system supporting Card, UPI
and Wallet payments.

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
Card charges 2% payment fee.

UPI charges no additional fee.

Wallet deducts the payment from its available balance.

## Important Note
Duck typing means Python checks whether an object
supports the required method rather than checking
its exact class.

Every payment object provides a pay() method.

The checkout() function works without checking
the payment type.
