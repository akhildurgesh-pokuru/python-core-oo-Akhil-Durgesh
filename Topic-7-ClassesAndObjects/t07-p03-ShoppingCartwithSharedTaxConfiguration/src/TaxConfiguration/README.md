
# Shopping Cart with Shared Tax Configuration

## Problem Statement
Create a shopping cart that calculates subtotal, GST tax
and final total.

The GST rate is shared by all carts using a class attribute.

## Features
- Add products to the cart.
- Store product name, price and quantity.
- Calculate subtotal.
- Calculate GST tax.
- Calculate final total.
- Create carts using a class method.
- Format money using a static method.

## Concepts Used
- Classes and Objects
- Class Attributes
- Instance Attributes
- @classmethod
- @staticmethod
- @property
- List and Tuples
- Exception Handling

## How to Run
Save the code as shopping_cart.py.

Run:
```bash
python shopping_cart.py
```

## Sample Input
```python
cart = Cart.from_items([
    ('Pen', 10, 5),
    ('Notebook', 50, 2)
])

print(cart.subtotal, cart.tax, cart.total)
```

## Sample Output
```text
150 27.0 177.0
```

## Expected Result
Subtotal = Rs. 150

GST (18%) = Rs. 27

Total = Rs. 177

## Important Notes
TAX_RATE is a class attribute shared by all carts.

@classmethod creates a cart from existing items.

@staticmethod formats money without accessing object data.

@property calculates values when accessed.
