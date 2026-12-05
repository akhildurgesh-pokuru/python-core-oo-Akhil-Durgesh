# Topic 12: Unit Testing with pytest

## Overview

This project demonstrates automated testing in Python using pytest.

It contains three practical problems covering coupon calculations, CSV report generation, and payment processing.

The main focus is writing fast, reliable, isolated, and repeatable tests without depending on real external services.

## Problems Covered

| Problem | Title | Implementation File | Test File |
|---|---|---|---|
| 12.1 | Coupon Engine | `coupon.py` | `test_coupon.py` |
| 12.2 | Sales Report | `sales_report.py` | `test_sales_report.py` |
| 12.3 | Payment Service | `payment_service.py` | `test_payment_service.py` |

---

## 12.1 Table-Driven Tests for a Coupon Engine

**Objective:** Implement a coupon engine and test different discount conditions.

### Implementation

- Created `apply_coupon(total, code)`.
- SAVE10 provides a 10% discount.
- FLAT200 deducts 200 without allowing a negative total.
- Invalid coupon codes raise `InvalidCouponError`.
- Negative cart totals raise `ValueError`.

### Testing

- Used `@pytest.mark.parametrize` to test multiple inputs.
- Used `assert` to compare actual and expected values.
- Used `pytest.raises()` to check exceptions.
- Tested the boundary where the discount exceeds the cart value.

### Sample Output

```text
900.0
800.0
0.0
InvalidCouponError
```

### Expected Test Result

```text
5 passed
```

**Concepts:** Parametrization, assertions, custom exceptions, boundary-value testing.

---

## 12.2 Fixtures and Temporary Files for a Sales Report

**Objective:** Generate a CSV sales report and test it without affecting real files.

### Implementation

- Created `write_summary(sales, path)`.
- Grouped sales by region.
- Calculated total sales for each region.
- Sorted region names alphabetically.
- Generated a CSV report.

### Testing

- Created a reusable `sales_data` fixture.
- Used the built-in `tmp_path` fixture for temporary files.
- Tested the generated CSV contents.
- Tested empty sales data.
- Checked that the original sales records were not modified.

### Sample Input

```python
sales = [
    {"region": "South", "amount": 100},
    {"region": "North", "amount": 150},
    {"region": "North", "amount": 100}
]
```

### Sample Output

```csv
region,total
North,250
South,100
```

### Expected Test Result

```text
3 passed
```

**Concepts:** Fixtures, `tmp_path`, CSV handling, file isolation, repeatable tests.

---

## 12.3 Testing a Payment Service with a Mocked Gateway

**Objective:** Test a payment service without making real payment gateway or network requests.

### Implementation

- Created `PaymentService(gateway)`.
- Implemented `pay(amount, token)`.
- Returned `PAID` when the gateway reports success.
- Retried up to three times after `GatewayTimeout`.
- Returned `FAILED` after all three attempts fail.

### Testing

- Used `unittest.mock.Mock` to create a fake gateway.
- Used `return_value` to simulate successful and failed responses.
- Used `side_effect` to simulate gateway timeouts.
- Used `call_count` to check the number of attempts.
- Used `assert_called_once_with()` to verify the gateway arguments.
- Used `assert_has_calls()` to verify retry calls.
- Used a pytest fixture to block socket connections.

### Sample Output

Successful payment:

```text
PAID
```

Payment timeout:

```text
FAILED
```

### Expected Test Result

```text
3 passed
```

**Concepts:** Mocking, `side_effect`, call assertions, retry logic, network isolation.

---

## Project Structure

```text
Topic12_Pytest/
│
├── 12.1_coupon_engine/
│   ├── coupon.py
│   ├── test_coupon.py
│   └── README.md
│
├── 12.2_sales_report/
│   ├── sales_report.py
│   ├── test_sales_report.py
│   └── README.md
│
├── 12.3_payment_service/
│   ├── payment_service.py
│   ├── test_payment_service.py
│   └── README.md
│
└── README.md
```

## Requirements

- Python 3.10 or newer.
- pytest.
- No external database or payment gateway is required.

Install pytest:

```bash
pip install pytest
```

## How to Run the Tests

Open a terminal inside the main project folder.

Run all tests together:

```bash
pytest -v
```

Run each problem separately:

```bash
pytest -v 12.1_coupon_engine/test_coupon.py

pytest -v 12.2_sales_report/test_sales_report.py

pytest -v 12.3_payment_service/test_payment_service.py
```

## Expected Combined Test Result

The project contains 11 test cases:

| Problem | Number of tests |
|---|---:|
| 12.1 Coupon Engine | 5 |
| 12.2 Sales Report | 3 |
| 12.3 Payment Service | 3 |
| **Total** | **11** |

Expected result:

```text
11 passed
```

Actual execution time may vary.

## Important pytest Concepts Learned

| Concept | Purpose |
|---|---|
| `assert` | Checks whether a result is correct |
| `@pytest.mark.parametrize` | Runs one test with multiple inputs |
| `pytest.raises()` | Checks whether an exception is raised |
| `@pytest.fixture` | Provides reusable test data or setup |
| `tmp_path` | Creates temporary directories for tests |
| `Mock()` | Creates fake objects for testing |
| `return_value` | Defines a mock's return value |
| `side_effect` | Simulates exceptions or different behavior |
| `call_count` | Checks how many times a function was called |
| `assert_called_once_with()` | Checks one exact function call |
| `monkeypatch` | Temporarily replaces objects or functions |
| Network blocking | Prevents accidental external connections during tests |

## Overall Learning Outcomes

After completing Topic 12, the following skills were learned:

1. Writing automated tests using pytest.
2. Testing multiple input combinations using parametrization.
3. Checking expected exceptions.
4. Testing boundary conditions.
5. Creating reusable fixtures.
6. Using temporary files for isolated testing.
7. Testing CSV file generation.
8. Mocking external services.
9. Simulating errors using `side_effect`.
10. Verifying function calls and retry attempts.
11. Preventing network access during tests.
12. Writing deterministic tests that do not depend on real external systems.

## Conclusion

pytest makes Python applications easier to test and maintain.

These three projects demonstrate how automated testing can be used in retail coupon systems, sales reporting applications, and payment services.

The main goal is to catch errors early, isolate tests from external dependencies, and make sure the application behaves correctly under both normal and failure conditions.