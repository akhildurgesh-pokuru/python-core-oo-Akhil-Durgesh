# 12.2 Fixtures and Temporary Files for a Sales Report

## Objective
Create a sales summary CSV and test it using pytest fixtures and temporary files.

## Problem Description
A reporting application groups sales by region and writes the totals into a CSV file. Tests must not modify the actual reports folder or affect each other.

## Files
- `sales_report.py` — Sales summary implementation.
- `test_sales_report.py` — Automated tests.

## Concepts Used
- `pytest.fixture`
- `tmp_path`
- CSV processing
- File handling
- Assertions
- Test isolation

## Implementation

The `write_summary(sales, path)` function:
1. Reads sales records.
2. Groups sales by region.
3. Adds the amounts for each region.
4. Sorts region names alphabetically.
5. Writes the results into a CSV file.

The `sales_data` fixture provides reusable sample data.

The built-in `tmp_path` fixture creates a separate temporary directory for each test.

## Sample Input

```python
sales = [
    {"region": "South", "amount": 100},
    {"region": "North", "amount": 150},
    {"region": "North", "amount": 100}
]
```

## Sample Output

```csv
region,total
North,250
South,100
```

## Tests Included
1. Checks the generated sales summary.
2. Checks an empty sales list.
3. Checks that the original sales data is not modified.

## How to Run

```bash
pytest -v test_sales_report.py
```

## Expected Test Result

```text
3 passed
```

## Learning Outcome
Learned how fixtures provide reusable test data and how `tmp_path` keeps file-based tests isolated and repeatable.