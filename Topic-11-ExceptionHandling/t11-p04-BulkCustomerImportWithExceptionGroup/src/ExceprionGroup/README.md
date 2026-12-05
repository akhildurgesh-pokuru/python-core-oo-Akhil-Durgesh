# 11.4 Bulk Customer Import with ExceptionGroup

## Objective
Validate multiple customer records and report all errors together instead of stopping at the first invalid record.

## Problem Description
A CRM system imports many customer records. It should import valid records and collect all invalid records for one combined error report.

## Concepts Used
- `ExceptionGroup`
- `except*`
- `ValueError`
- `KeyError`
- Record validation
- Batch processing

## Implementation
The `import_customers(records)` function:
1. Checks whether each record contains an age.
2. Checks whether age is an integer.
3. Rejects negative ages.
4. Stores valid customer IDs.
5. Collects invalid records as exceptions.
6. Raises one `ExceptionGroup` after checking all records.

The errors are handled separately using:
- `except* ValueError`
- `except* KeyError`

## Sample Input

```python
records = [
    {'id': 1, 'age': 30},
    {'id': 2, 'age': -5},
    {'id': 3},
    {'id': 4, 'age': 'x'}
]

import_customers(records)
```

## Sample Output

```text
imported ids: [1]
ValueError group: ['id 2: age must be >= 0', 'id 4: age must be int']
KeyError group: ["'id 3: missing age'"]
```

## Requirements
Python 3.11 or newer is required for `ExceptionGroup` and `except*`.

## How to Run

```bash
python bulk_customer_import.py
```

## Learning Outcome
Learned how to collect multiple exceptions using `ExceptionGroup` and handle different exception types using `except*`.