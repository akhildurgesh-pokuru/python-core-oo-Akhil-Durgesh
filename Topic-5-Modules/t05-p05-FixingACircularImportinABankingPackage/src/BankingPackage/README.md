# Fixing a Circular Import in a Banking Package

## Problem Description

In Python, a circular import occurs when two or more modules depend on each other directly or indirectly.

In this banking package, the `accounts.py` and `transactions.py` modules depend on each other. When Python tries to import these modules, it may encounter a partially initialized module, resulting in an ImportError.

### Original Error

```text
ImportError: cannot import name 'Transaction' from partially initialized module 'bank.transactions'
```

### Objective

Fix the circular import problem using two different approaches:

1. Extract shared types into `bank/types.py`.
2. Use `typing.TYPE_CHECKING` with string annotations.

Both approaches should support static type checking using mypy.

---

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

---

## Approach A: Extract Shared Types into types.py

### Explanation

In this approach, shared type definitions are moved into a separate module called `types.py`.

Instead of importing `Account` and `Transaction` directly into each other, both modules depend on the shared types module.

This removes the circular dependency between the two modules.

### Implementation

- Created `bank/types.py` to define shared protocols.
- Modified `accounts.py` to use the shared type definitions.
- Modified `transactions.py` to use the shared type definitions.
- Removed unnecessary direct dependencies between the modules.

### Advantages

- Separates shared type definitions from business logic.
- Reduces direct dependencies between modules.
- Makes the package easier to maintain and extend.

---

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

---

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

---

## Comparison of Both Approaches

| Feature | Approach A | Approach B |
|---|---|---|
| Technique | Shared types using Protocol | TYPE_CHECKING |
| Additional module | types.py | Not required |
| Runtime circular imports | Avoided | Avoided |
| Static type checking | Supported | Supported |
| Code structure | Shared type definitions | Existing class structure |

---

## Preferred Approach

I prefer **Approach B: Using TYPE_CHECKING and String Annotations**.

The main reason is that it provides a simple solution without introducing additional protocol definitions.

It maintains the existing class structure, avoids unnecessary runtime imports, and allows mypy to perform static type checking.

Approach A is also useful when multiple modules need common interfaces or shared type definitions.

---

## Conclusion

In this exercise, I understood how circular imports occur in Python and how they affect module initialization.

I implemented two different solutions:

1. Extracting shared types into a separate module.
2. Using `typing.TYPE_CHECKING` and string annotations.

Both approaches eliminate the circular import dependency while maintaining compatibility with mypy.

This exercise helped me understand Python module dependencies, package organization, type annotations, and static type checking.