# Python Modules and Packages – Practical Projects

## 📌 Project Overview

This repository contains a collection of Python projects designed to demonstrate the practical implementation of Python modules, packages, sub-packages, modular programming, code reusability, and type checking.

Each project focuses on solving a real-world problem by organizing Python code into reusable functions and logically separated modules.

The repository covers four practical applications:

1. User Signup Validation System
2. Unit Conversion Module
3. E-Commerce Package
4. Banking Package – Circular Import Resolution

---

# 1. User Signup Validation System Using Python Modules

## Project Description

This project demonstrates a modular user signup validation system using separate Python files.

It consists of two modules:

- `validators.py` – Contains reusable email and password validation functions.
- `signup.py` – Imports the validation functions and combines their results to determine whether a signup request is valid.

The application checks email format and password strength before returning the signup result.

## Key Features

- **Email Validation:** Checks whether an email follows a basic email address format.
- **Password Strength Validation:** Verifies password security requirements.
- **Minimum Password Length:** Requires at least 8 characters.
- **Uppercase Validation:** Requires at least one uppercase letter.
- **Digit Validation:** Requires at least one numeric digit.
- **Symbol Validation:** Requires at least one special character.
- **Modular Programming:** Separates validation logic into independent modules.
- **Combined Validation:** Returns all validation errors in a single dictionary.

## Project Structure

```text
SignupValidation/
│
├── validators.py
└── signup.py
```

## Module Responsibilities

### validators.py

Contains two reusable functions:

**1. `is_valid_email(text)`**

- Accepts an email address.
- Uses regular expressions to validate the email format.
- Returns `True` if valid; otherwise, returns `False`.

**2. `is_strong_password(text)`**

- Checks whether the password contains at least 8 characters.
- Checks for at least one uppercase letter.
- Checks for at least one digit.
- Checks for at least one special symbol.
- Returns `True` only when all conditions are satisfied.

### signup.py

Contains the main signup function:

**`signup(email, password)`**

- Accepts an email and password.
- Calls the email validation function.
- Calls the password validation function.
- Collects validation errors in a list.
- Returns a dictionary containing signup status and errors.

## Sample Input

```python
signup('asha@x.com', 'Passw0rd!')
signup('asha', 'abc')
```

## Sample Output

```python
{'ok': True, 'errors': []}

{'ok': False, 'errors': ['invalid_email', 'weak_password']}
```

## How It Works

1. The `signup()` function receives an email and password.
2. It calls `is_valid_email()` from the imported validators module.
3. If the email is invalid, it adds `invalid_email` to the errors list.
4. It calls `is_strong_password()` to check password requirements.
5. If the password is weak, it adds `weak_password` to the errors list.
6. It checks whether the errors list is empty.
7. If there are no errors, it returns `True` for the `ok` field.
8. Otherwise, it returns `False` along with the identified errors.

## Concepts Covered

- Python Modules
- Module Importing
- Code Reusability
- Modular Programming
- User Input Validation
- Python Functions
- Regular Expressions (`re` module)
- Conditional Statements
- Lists and Dictionaries
- Boolean Return Values
- String Handling

## How to Run

1. Install Python 3.
2. Create a folder named `SignupValidation`.
3. Create `validators.py` and `signup.py`.
4. Add the respective program code.
5. Open the terminal inside the project directory.
6. Execute:

```bash
python3 signup.py
```

**Note:** Both Python files must be present in the same directory for the import to work correctly.

## Real-World Applications

- User registration systems
- E-commerce account creation
- Banking application signup pages
- Employee management portals
- Online learning platforms
- Web application authentication systems

---

# 2. Unit Conversion Module Using Python Packages

## Project Description

This project demonstrates how to create a reusable unit conversion module using Python packages and module execution.

It provides two conversion functions:

- `km_to_miles()` – Converts kilometers into miles.
- `kg_to_lb()` – Converts kilograms into pounds.

The program uses module-level constants to store conversion rates and implements a `main()` function to handle command-line arguments.

It also uses the `if __name__ == "__main__"` guard to ensure that the program executes only when the module is run directly.

## Key Features

- **Module Constants:** Stores conversion factors as reusable constants.
- **Kilometer Conversion:** Converts kilometers into miles.
- **Kilogram Conversion:** Converts kilograms into pounds.
- **Reusable Functions:** Separates conversion logic into independent functions.
- **Command-Line Arguments:** Accepts values and units through the terminal.
- **Main Function:** Handles input processing and displays results.
- **Main Guard:** Prevents unwanted execution when the module is imported.
- **Python Packages:** Organizes the module inside a `logistics` package.
- **Formatted Output:** Displays results rounded to two decimal places.

## Project Structure

```text
PythonProject/
│
└── logistics/
    ├── __init__.py
    └── units.py
```

## Module Responsibilities

### 1. `__init__.py`

An empty initialization file that identifies the `logistics` directory as a Python package.

### 2. `units.py`

Contains the conversion constants and functions.

**Constants:**

```python
KM_TO_MILES = 0.621371
KG_TO_LB = 2.20462
```

**Functions:**

- `km_to_miles(km)` – Converts kilometers into miles.
- `kg_to_lb(kg)` – Converts kilograms into pounds.
- `main()` – Reads command-line arguments, performs the appropriate conversion, and displays the result.

## Conversion Formulas

**Kilometers to Miles**

```text
Miles = Kilometers × 0.621371
```

**Kilograms to Pounds**

```text
Pounds = Kilograms × 2.20462
```

## Sample Input and Output

**Example 1: Kilometers to Miles**

Input:

```bash
python -m logistics.units 5 km
```

Output:

```text
3.11 miles
```

**Example 2: Kilograms to Pounds**

Input:

```bash
python -m logistics.units 10 kg
```

Output:

```text
22.05 pounds
```

## How It Works

1. The program defines conversion constants at the module level.
2. The `km_to_miles()` function multiplies the kilometer value by the conversion factor.
3. The `kg_to_lb()` function multiplies the kilogram value by its conversion factor.
4. The `main()` function reads arguments using `sys.argv`.
5. It checks the supplied unit and calls the appropriate conversion function.
6. The result is displayed using an f-string with two decimal places.
7. The `if __name__ == "__main__"` condition ensures that `main()` executes only when the module is run directly.

## Importing the Module

The conversion functions can also be imported into another Python file.

```python
from logistics.units import km_to_miles, kg_to_lb

print(km_to_miles(5))
print(kg_to_lb(10))
```

Importing the module does not execute `main()` or print its command-line output because of the main guard.

## Concepts Covered

- Python Modules
- Python Packages
- Module-Level Constants
- User-Defined Functions
- Code Reusability
- Command-Line Arguments (`sys.argv`)
- Main Function
- Main Execution Guard
- Module Importing
- Conditional Statements
- Arithmetic Operations
- F-Strings
- Number Formatting
- Module Execution Using `-m`

## How to Run

1. Install Python 3.
2. Create a directory named `PythonProject`.
3. Inside it, create a folder named `logistics`.
4. Create an empty `__init__.py` file inside `logistics`.
5. Create `units.py` and add the program code.
6. Open the terminal inside `PythonProject`.
7. Execute:

```bash
python3 -m logistics.units 5 km
```

**Important:** Run the command from the parent directory containing the `logistics` package.

## Real-World Applications

- Logistics and transportation applications
- Shipping and delivery management systems
- Warehouse management software
- Travel and distance calculation applications
- Fitness and weight tracking applications
- International measurement conversion tools

---

# 3. E-Commerce Package Using Python

## Project Description

This project demonstrates how to create a structured Python package named `ecom` with multiple sub-packages.

The package contains pricing and inventory modules. It uses `__init__.py` files to initialize packages and expose functions.

Relative imports are used to access modules within the package.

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

- `check_stock()` – Checks whether the required quantity is available.
- `update_stock()` – Reduces the available stock after a successful purchase.

### 3. Order Module

The `order.py` module contains the `calculate_total()` function.

It performs the following operations:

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

## GST Calculation

**Input:**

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
3. Add the Python files with their corresponding code.
4. Open the terminal inside `EcommerceProject`.
5. Execute:

```bash
python3 -c "from ecom import calculate_total; print(calculate_total([1000], gst_rate=0.18))"
```

## Real-World Applications

This package structure can be used in e-commerce applications to manage:

- Product pricing and tax calculations
- Discount and promotional offers
- Product availability and stock management
- Order total calculations

---

# 4. Fixing a Circular Import in a Banking Package

## Problem Description

In Python, a circular import occurs when two or more modules depend on each other directly or indirectly.

In this banking package, the `accounts.py` and `transactions.py` modules depend on each other.

When Python tries to import these modules, it may encounter a partially initialized module, resulting in an ImportError.

### Original Error

```text
ImportError: cannot import name 'Transaction' from partially initialized module 'bank.transactions'
```

## Objective

Fix the circular import problem using two different approaches:

1. Extract shared types into `bank/types.py`.
2. Use `typing.TYPE_CHECKING` with string annotations.

Both approaches should support static type checking using mypy.

## Project Structure

```text
BankingPackage/
│
├── bank/
│   ├── __init__.py
│   ├── accounts.py
│   ├── transactions.py
│   └── types.py
│
├── pyproject.toml
├── requirements-dev.txt
└── README.md
```

## Approach A: Extract Shared Types into types.py

### Explanation

In this approach, shared type definitions are moved into a separate module called `types.py`.

Instead of importing `Account` and `Transaction` directly into each other, both modules depend on the shared types module.

This removes the circular dependency between the modules.

### Implementation

- Created `bank/types.py` to define shared protocols.
- Modified `accounts.py` to use the shared type definitions.
- Modified `transactions.py` to use the shared type definitions.
- Removed unnecessary direct dependencies between the modules.

### Advantages

- Separates shared type definitions from business logic.
- Reduces direct dependencies between modules.
- Makes the package easier to maintain and extend.

## Approach B: Using TYPE_CHECKING and String Annotations

### Explanation

Python provides `typing.TYPE_CHECKING` to distinguish between runtime execution and static type checking.

The `TYPE_CHECKING` condition is False during normal Python execution but is treated as True by static type checkers such as mypy.

By placing imports inside this condition, Python does not execute those imports at runtime.

String annotations and postponed annotation evaluation allow us to refer to classes without requiring runtime imports.

### Implementation

- Imported `TYPE_CHECKING` from the typing module.
- Placed cross-module imports inside `if TYPE_CHECKING:`.
- Used string-compatible type annotations.
- Used `from __future__ import annotations` at the beginning of the modules.

### Advantages

- Prevents unnecessary runtime imports.
- Preserves the original class structure.
- Supports static type checking.
- Avoids circular import errors.

## Testing and Verification

The following commands were used to verify both implementations.

### 1. Test Account Module Import

```bash
python3 -c "import bank.accounts; print('OK')"
```

Expected output:

```text
OK
```

### 2. Test Transaction Module Import

```bash
python3 -c "import bank.transactions; print('OK')"
```

Expected output:

```text
OK
```

### 3. Test Both Module Imports

```bash
python3 -c "import bank.accounts, bank.transactions; print('OK')"
```

Expected output:

```text
OK
```

### 4. Run Mypy

Install mypy:

```bash
python3 -m pip install mypy
```

Run the static type checker:

```bash
python3 -m mypy bank
```

Expected output:

```text
Success: no issues found in 3 source files
```

## Comparison of Both Approaches

| Feature | Approach A | Approach B |
|---|---|---|
| Technique | Shared types using Protocol | TYPE_CHECKING |
| Additional module | types.py | Not required |
| Runtime circular imports | Avoided | Avoided |
| Static type checking | Supported | Supported |
| Code structure | Shared type definitions | Existing class structure |

## Preferred Approach

I prefer **Approach B: Using TYPE_CHECKING and String Annotations**.

The main reason is that it provides a simple solution without introducing additional protocol definitions.

It maintains the existing class structure, avoids unnecessary runtime imports, and allows mypy to perform static type checking.

Approach A is also useful when multiple modules need common interfaces or shared type definitions.

## Concepts Covered

- Python Packages and Modules
- Circular Imports
- Module Dependencies
- `typing.TYPE_CHECKING`
- String Annotations
- `from __future__ import annotations`
- Protocols
- Static Type Checking
- Mypy
- ImportError Handling
- Package Organization

## Real-World Applications

- Banking account management systems
- Financial transaction processing
- Large Python applications with interconnected modules
- Enterprise application development
- Applications requiring static type checking

---

# Overall Learning Outcomes

Through these four projects, I gained practical knowledge of Python modules, packages, sub-packages, imports, reusable functions, and modular programming.

The projects helped me understand how to organize Python applications into independent components and how different modules communicate with each other.

### Technical Skills Gained

- Creating and importing Python modules.
- Organizing code using packages and sub-packages.
- Working with `__init__.py` files.
- Implementing relative and absolute imports.
- Developing reusable functions.
- Using module-level constants.
- Handling command-line arguments with `sys.argv`.
- Understanding the `if __name__ == "__main__"` execution guard.
- Implementing regular-expression-based validation.
- Understanding and resolving circular imports.
- Using `typing.TYPE_CHECKING` and string annotations.
- Performing static type checking with mypy.

# Conclusion

This repository demonstrates the practical use of Python modules and packages through four different real-world scenarios.

Starting with basic user input validation, the projects progress towards package development, e-commerce functionality, and resolving circular dependencies in a banking application.

These exercises provide a strong foundation for developing structured, reusable, maintainable, and scalable Python applications.