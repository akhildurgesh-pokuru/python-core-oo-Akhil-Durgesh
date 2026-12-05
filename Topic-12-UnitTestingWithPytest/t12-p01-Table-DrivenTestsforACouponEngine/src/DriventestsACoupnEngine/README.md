# 12.1 Table-Driven Tests for a Coupon Engine

## Objective
Implement a coupon engine and test different coupon conditions using pytest parametrization.

## Problem Description
A retailer provides two coupon codes:
- `SAVE10`: Gives a 10% discount.
- `FLAT200`: Deducts 200 from the cart total but never allows the total to go below zero.

Invalid coupon codes must raise `InvalidCouponError`.

## Files
- `coupon.py` — Coupon implementation.
- `test_coupon.py` — Automated tests.

## Concepts Used
- `pytest`
- `@pytest.mark.parametrize`
- `assert`
- `pytest.raises()`
- Custom exceptions
- Boundary-value testing

## Implementation
The `apply_coupon(total, code)` function checks the coupon code and calculates the discount.

The test file checks:
1. SAVE10 discount.
2. FLAT200 discount.
3. FLAT200 when the cart value is less than 200.
4. Invalid coupon code.
5. Negative cart total.

## Sample Input

```python
apply_coupon(1000, "SAVE10")
apply_coupon(1000, "FLAT200")
apply_coupon(150, "FLAT200")
apply_coupon(1000, "BAD")
```

## Sample Output

```text
900.0
800.0
0.0
InvalidCouponError
```

## How to Run

Install pytest:

```bash
pip install pytest
```

Run the tests:

```bash
pytest -v test_coupon.py
```

## Expected Test Result

```text
5 passed
```

## Learning Outcome
Learned how to write parametrized tests, check expected exceptions, and test important boundary conditions.