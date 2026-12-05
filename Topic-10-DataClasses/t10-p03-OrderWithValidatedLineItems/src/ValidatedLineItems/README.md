# 10.3 Order with Validated Line Items

## Objective
Create Order and LineItem dataclasses with validation and automatic total calculation.

## Problem Description
An order management system must reject invalid information before processing payments. Product quantities must be positive, and product prices cannot be negative.

## Concepts Used
- `@dataclass`
- `__post_init__()`
- `@property`
- `ValueError`
- Data validation

## Implementation

Two dataclasses are created:

**LineItem**
- `sku`: Product identification number.
- `qty`: Product quantity.
- `unit_price`: Price per unit.

**Order**
- `order_id`: Unique order identification.
- `items`: List of line items.
- `total`: Calculated total order amount.

The `__post_init__()` method validates the quantity and unit price immediately after object creation.

The `total` property calculates:

```python
sum(item.qty * item.unit_price for item in self.items)
```

## Sample Input

```python
order = Order(
    'O1',
    [
        LineItem('P1', 2, 499.0),
        LineItem('P2', 1, 150.0)
    ]
)

print(order.total)
```

## Sample Output

```text
1148.0
ValueError: qty must be positive for sku P2
```

## How to Run

```bash
python order_validation.py
```

## Learning Outcome
Learned how to validate dataclass objects using `__post_init__()` and calculate values using properties.