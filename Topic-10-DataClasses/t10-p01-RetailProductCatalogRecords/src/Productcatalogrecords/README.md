# 10.1 Retail Product Catalog Records

## Objective
Create an immutable Product class using Python dataclasses and sort products based on their prices.

## Problem Description
A retail catalog stores product details such as SKU, name, and price. Once loaded, product records should not be modified accidentally. Products must also be sortable by price.

## Concepts Used
- `@dataclass`
- `frozen=True`
- `sorted()`
- `lambda`
- `FrozenInstanceError`

## Implementation
The `Product` class contains three fields:
- `sku`: Product identification number.
- `name`: Product name.
- `price`: Product price.

The `frozen=True` option prevents modification of product attributes after object creation.

Products are sorted using:

```python
sorted(items, key=lambda p: p.price)
```

## Sample Input

```python
items = [
    Product('P3', 'Mouse', 499),
    Product('P1', 'Keyboard', 1299),
    Product('P2', 'Cable', 99)
]
```

## Sample Output

```text
['Cable', 'Mouse', 'Keyboard']
FrozenInstanceError: cannot assign to field 'price'
```

## How to Run

```bash
python product_catalog.py
```

## Learning Outcome
Learned how to create immutable data records and sort objects using dataclasses.