# Employee Salary Hike – Engineering Department

## Project Description

This Python program identifies employees belonging to the Engineering department and calculates their updated salaries after applying a 10% salary hike. It uses dictionaries, list comprehension, and conditional filtering.

- **Employees:** Contains a list of employees along with their department and current salary details.
- **Employee Details:** Each employee is stored in a dictionary containing their department (`dept`) and salary (`sal`).
- **Department Filtering:** Uses list comprehension to select only employees whose department is `Eng`.
- **Salary Calculation:** Increases the salary of selected employees by 10% using the formula `salary * 1.10`.
- **Dictionary Unpacking:** Uses `**info` to preserve the existing employee details while updating the salary.
- **Type Conversion:** Uses `int()` to convert the updated salary into an integer.
- **Final Output:** Stores and prints the employee details along with their increased salaries.

## Sample Output

```python
[
    {'asha': {'dept': 'Eng', 'sal': 88000}},
    {'meena': {'dept': 'Eng', 'sal': 99000}}
]
```

## Concepts Used

- Python Lists
- Nested Dictionaries
- List Comprehension
- Dictionary Unpacking (`**`)
- Nested For Loops
- Conditional Filtering (`if`)
- Arithmetic Operations
- Type Conversion (`int()`)

## Conclusion

This program demonstrates how list comprehension and dictionary unpacking can be used to filter employees based on their department and update their salaries efficiently. It applies a 10% salary hike only to Engineering employees while preserving their existing department details.