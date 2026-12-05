# Topic 11: Exception Handling in Python

## Overview

This project demonstrates how Python exception handling is used in real-world applications.

It contains five practical problems covering invalid user input, file processing, API errors, batch validation, and rollback of business operations.

## Problems Covered

| Problem | Title | Python File |
|---|---|---|
| 11.1 | ATM Withdrawal Flow | `atm_withdrawal.py` |
| 11.2 | Safe CSV Upload Processing | `csv_payment_processor.py` |
| 11.3 | Consistent API Error Responses | `api_error_handler.py` |
| 11.4 | Bulk Customer Import | `bulk_customer_import.py` |
| 11.5 | Order Fulfillment with Rollback | `order_saga.py` |

---

## 11.1 ATM Withdrawal Flow

**Objective:** Handle invalid ATM input and insufficient funds without crashing.

**Implementation:**
- Created `atm_withdraw(balance, user_input)`.
- Used `try` to convert the input into a number.
- Used `except ValueError` for invalid input.
- Used `else` for successful conversion.
- Checked whether the balance was sufficient before withdrawal.

**Sample Output:**

```text
Dispensed 500. Balance: 1500
Please enter a valid number
Insufficient funds. Balance: 2000
```

**Concepts:** `try`, `except`, `else`, `ValueError`.

---

## 11.2 Safe CSV Upload Processing with Clean-up

**Objective:** Process valid CSV payment rows while collecting invalid rows and guaranteeing cleanup.

**Implementation:**
- Created a custom `InvalidAmountError`.
- Read payment records using the CSV module.
- Processed each row independently.
- Stored failures as `(line_number, message)`.
- Used `with` to automatically close files.
- Used `finally` to remove the temporary lock file.

**Sample CSV:**

```csv
id,amount
1,100
2,abc
3,300
```

**Sample Output:**

```text
{'processed': 2, 'failed': [(3, 'invalid amount: abc')], 'total': 400.0}
```

**Concepts:** `with`, `try`, `finally`, custom exceptions, row-level exception handling.

---

## 11.3 Consistent API Error Responses

**Objective:** Return a consistent API error structure without exposing internal system details.

**Implementation:**
- Created `AppError` as the base exception.
- Created `UserNotFound` with status 404.
- Created `ServiceUnavailable` with status 503.
- Implemented `to_response(exc)`.
- Used `raise ServiceUnavailable(...) from exc` to preserve the original cause.
- Logged internal errors without returning sensitive details to clients.
- Returned a generic 500 response for unknown exceptions.

**Sample Output:**

```text
(404, {'error': {'code': 'USER_NOT_FOUND', 'message': 'User 42 not found'}})
(503, {'error': {'code': 'SERVICE_UNAVAILABLE', 'message': 'orders is unavailable'}})
(500, {'error': {'code': 'INTERNAL', 'message': 'Internal server error'}})
```

**Concepts:** Exception hierarchy, custom exceptions, exception chaining, logging, HTTP status codes.

---

## 11.4 Bulk Customer Import with ExceptionGroup

**Objective:** Validate multiple customer records and report all errors together.

**Implementation:**
- Validated customer ages.
- Collected valid customer IDs.
- Collected invalid records as exceptions.
- Raised one `ExceptionGroup` containing the errors.
- Used `except* ValueError` and `except* KeyError` to handle different error types.

**Sample Output:**

```text
imported ids: [1]
ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']
KeyError group: ['id 3: missing age']
```

**Concepts:** `ExceptionGroup`, `except*`, `ValueError`, `KeyError`, batch validation.

**Requirement:** Python 3.11 or newer.

---

## 11.5 Order Fulfillment with Rollback of Completed Steps

**Objective:** Roll back completed business operations when a later operation fails.

**Implementation:**
- Implemented a Saga runner.
- Each step contains an action and a compensation function.
- Executed stock reservation, card charging, and shipment creation.
- Recorded successful and failed operations.
- Executed compensations in reverse order after failure.
- Continued rollback even if a compensation failed.

**Sample Output:**

```text
[
    'reserve_stock:ok',
    'charge_card:ok',
    'create_shipment:FAILED',
    'refund:ok',
    'release_stock:ok'
]
```

**Concepts:** Saga pattern, compensation functions, rollback, reverse execution, exception handling.

---

## Project Structure

```text
Topic11_ExceptionHandling/
│
├── atm_withdrawal.py
├── csv_payment_processor.py
├── api_error_handler.py
├── bulk_customer_import.py
├── order_saga.py
│
├── README_11.1.md
├── README_11.2.md
├── README_11.3.md
├── README_11.4.md
├── README_11.5.md
│
└── README.md
```

## Requirements

- Python 3.10 or newer for most programs.
- Python 3.11 or newer for Problem 11.4 (`ExceptionGroup` and `except*`).
- No external packages are required.

## How to Run

Open the terminal inside the project folder.

Run each program separately:

```bash
python atm_withdrawal.py
python csv_payment_processor.py
python api_error_handler.py
python bulk_customer_import.py
python order_saga.py
```

## Important Exception Handling Concepts

| Concept | Purpose |
|---|---|
| `try` | Executes code that may raise an exception |
| `except` | Handles an exception |
| `else` | Runs when the `try` block completes without an exception |
| `finally` | Runs whether an exception occurs or not |
| `raise` | Manually raises an exception |
| Custom exception | Creates application-specific errors |
| `raise ... from` | Connects an exception to its original cause |
| `ExceptionGroup` | Groups multiple exceptions together |
| `except*` | Handles matching exceptions inside an exception group |
| `with` | Manages resources and ensures cleanup |

## Overall Learning Outcomes

After completing Topic 11, the following skills were learned:

1. Handling invalid user input using specific exceptions.
2. Using `try`, `except`, and `else`.
3. Processing CSV files safely.
4. Using `finally` for guaranteed cleanup.
5. Creating custom exception classes.
6. Building exception hierarchies.
7. Chaining exceptions using `raise from`.
8. Preventing sensitive internal errors from reaching API clients.
9. Grouping multiple exceptions using `ExceptionGroup`.
10. Handling different exception types using `except*`.
11. Implementing rollback through compensation functions.
12. Understanding the Saga pattern in distributed systems.

## Conclusion

Exception handling helps applications recover from unexpected situations instead of crashing.

These five programs demonstrate how Python exception handling is applied in ATM systems, financial file processing, public APIs, CRM imports, and distributed order fulfilment systems.