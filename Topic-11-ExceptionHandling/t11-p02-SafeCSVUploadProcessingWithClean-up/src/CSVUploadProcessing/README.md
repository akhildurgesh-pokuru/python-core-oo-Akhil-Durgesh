# 11.2 Safe CSV Upload Processing with Clean-up

## Objective
Process CSV payment records while continuing after invalid rows and guaranteeing resource cleanup.

## Problem Description
A finance system processes payment records from a CSV file. One invalid row should not stop the other records from being processed. The file must close and the temporary lock file must be removed.

## Concepts Used
- `csv` module
- `with` statement
- `try` and `finally`
- Custom exception
- `InvalidAmountError`
- Row-level exception handling

## Implementation
The program:
1. Reads a CSV file containing `id` and `amount`.
2. Processes each row independently.
3. Converts the amount into a number.
4. Collects invalid rows as `(line_number, message)`.
5. Continues processing valid rows.
6. Uses `with` to automatically close files.
7. Uses `finally` to remove the temporary lock file.

A custom `InvalidAmountError` is defined for negative amounts.

## Sample CSV

```csv
id,amount
1,100
2,abc
3,300
```

## Sample Output

```text
{'processed': 2, 'failed': [(3, 'invalid amount: abc')], 'total': 400.0}
```

## How to Run

```bash
python csv_payment_processor.py
```

The program creates its own temporary sample CSV file, processes it, and removes it afterward.

## Learning Outcome
Learned partial-failure handling, custom exceptions, automatic file closing, and guaranteed cleanup with `finally`.