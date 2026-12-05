
# Employee Class

## Problem Statement
Create an Employee class with employee ID, name, department
and salary.

Implement:
- __str__() for human-readable output.
- __repr__() for developer-friendly output.

## Features
- Store employee details.
- Display employee information.
- Provide debugging-friendly representation.

## Concepts Used
- Classes and Objects
- Constructor (__init__)
- Instance Variables
- __str__()
- __repr__()

## How to Run
Save the code as employee.py.

Run:
```bash
python employee.py
```

## Sample Input
```python
e = Employee(101, 'Asha', 'Engineering', 80000)
print(e)
print(repr(e))
```

## Sample Output
```text
Asha (101) - Engineering
Employee(emp_id=101, name='Asha', dept='Engineering', salary=80000)
```

## Expected Result
__str__() displays information in a simple format for users.

__repr__() displays detailed information useful for developers
during debugging.
