# E-Commerce Package Using Python

## Project Overview

This project demonstrates how to create a structured Python package named `ecom` with multiple sub-packages.

The package contains pricing and inventory modules. It uses `__init__.py` files to initialize packages and expose functions. Relative imports are used to access modules within the package.

## Project Structure

```text
EcommerceProject/
│
└── ecom/
    ├── __init__.py
    ├── order.py
    │
    ├── pricing/
    │   ├── __init__.py
    │   ├── tax.py
    │   └── discount.py
    │
    └── inventory/
        ├── __init__.py
        └── stock.py
```

## Modules and Their Responsibilities

### 1. Pricing Package

The `pricing` sub-package contains two modules.

**tax.py**
- Provides the `gst()` function.
- Calculates GST based on the given amount and tax rate.
- Uses 18% as the default GST rate.

**discount.py**
- Provides the `apply_discount()` function.
- Calculates discounts using a percentage.
- Returns the amount after applying the discount.

### 2. Inventory Package

The `inventory` sub-package contains the `stock.py` module.

It provides two functions:

- `check_stock()`: Checks whether the required quantity is available.
- `update_stock()`: Reduces the available stock after a successful purchase.

### 3. Order Module

The `order.py` module contains the `calculate_total()` function.

It:
1. Calculates the subtotal of all items.
2. Applies the discount, if provided.
3. Calculates GST on the discounted amount.
4. Returns the final payable amount.

### 4. Top-Level Package

The main `ecom/__init__.py` file imports `calculate_total` from `order.py`.

This allows users to import the function directly:

```python
from ecom import calculate_total
```

## Sample Execution

**Input:**

```python
from ecom import calculate_total

print(calculate_total([1000], gst_rate=0.18))
```

**Output:**

```text
1180.0
```

**GST Calculation:**

```python
from ecom.pricing.tax import gst

print(gst(1000))
```

**Output:**

```text
180.0
```

## Key Python Concepts Used

- **Python Packages:** Organizing related modules into directories.
- **Sub-packages:** Creating packages inside another package.
- **`__init__.py`:** Initializing packages and exposing selected functions.
- **Relative Imports:** Importing modules using relative paths such as `from .pricing.tax import gst`.
- **Modular Programming:** Dividing application functionality into smaller reusable modules.
- **Function Reusability:** Using functions across different modules without duplicating code.

## How to Run

1. Create the `EcommerceProject` directory.
2. Create the `ecom` package and its sub-packages.
3. Add the Python files with the corresponding code.
4. Open the terminal inside `EcommerceProject`.
5. Execute:

```bash
python3 -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
```

## Real-World Applications

This package structure can be used in e-commerce applications to manage:

- Product pricing and tax calculations.
- Discount and promotional offers.
- Product availability and stock management.
- Order total calculations.

## Conclusion

This project demonstrates how Python packages and sub-packages help organize a larger application. It also shows how `__init__.py` and relative imports make functions accessible and reusable across different modules.