# Topic 10: Dataclasses in Python

## Overview

This topic covers Python dataclasses for creating simple, structured data-holding classes with less boilerplate code.

The five programs demonstrate immutability, safe defaults, validation, serialization, ordering, and event sourcing.

## Problems Covered

### 10.1 Retail Product Catalog Records
**File:** `product_catalog.py`

- Created a `Product` dataclass using `@dataclass(frozen=True)`.
- Sorted products by price using `sorted()`.
- Demonstrated `FrozenInstanceError` when attempting to modify a frozen object.

**Sample output:**
```text
['Cable', 'Mouse', 'Keyboard']
FrozenInstanceError: cannot assign to field 'price'
```

**Concepts:** Dataclasses, frozen objects, sorting, `FrozenInstanceError`.

### 10.2 Patient Record with Safe Defaults
**File:** `patient_record.py`

- Created a `Patient` dataclass.
- Used `field(default_factory=list)` for allergies.
- Demonstrated that two patients have separate allergy lists.

**Sample output:**
```text
Patient(name='Asha', age=34, allergies=['penicillin'])
[]
```

**Concepts:** `field()`, `default_factory`, mutable defaults.

### 10.3 Order with Validated Line Items
**File:** `order_validation.py`

- Created `LineItem` and `Order` dataclasses.
- Used `__post_init__()` to validate quantity and price.
- Used `@property` to calculate the order total.
- Raised `ValueError` for invalid data.

**Sample output:**
```text
1148.0
ValueError: qty must be positive for sku P2
```

**Concepts:** `__post_init__()`, validation, properties, exceptions.

### 10.4 Application Configuration Loader
**File:** `config_loader.py`

- Created a `Config` dataclass with default values.
- Implemented `from_dict()` to ignore unknown keys and log warnings.
- Used `asdict()` and JSON serialization.
- Used `replace()` to create a modified copy.

**Sample output:**
```text
WARNING: ignoring unknown config keys: extra
Config(host='prod.db', port=5432, debug=False, tags=[])
True
```

**Concepts:** `fields()`, `asdict()`, `replace()`, JSON serialization, logging.

### 10.5 Event-Sourced Account with Typed Events
**File:** `event_account.py`

- Created immutable `Deposited` and `Withdrawn` event dataclasses.
- Used `frozen=True`, `slots=True`, and `kw_only=True`.
- Implemented `to_dict()` and `from_dict()` using a type registry.
- Implemented `replay()` to calculate the account balance.
- Raised `UnknownEventError` for unsupported event types.

**Sample output:**
```text
300
[{'type': 'Deposited', 'account_id': 'A1', 'amount': 500}, {'type': 'Withdrawn', 'account_id': 'A1', 'amount': 200}]
300
```

**Concepts:** Frozen dataclasses, slots, keyword-only fields, event sourcing, serialization, custom exceptions.

## Project Structure

```text
Topic10_Dataclasses/
│
├── product_catalog.py
├── patient_record.py
├── order_validation.py
├── config_loader.py
├── event_account.py
│
└── README.md
```

## Requirements

- Python 3.7 or later for basic dataclasses.
- Python 3.10 or later for `slots=True` and `kw_only=True`.
- No external libraries are required.

## How to Run

Open a terminal in the project folder and run each program:

```bash
python product_catalog.py
python patient_record.py
python order_validation.py
python config_loader.py
python event_account.py
```

## Key Learning Outcomes

After completing this topic, you will understand:

1. How to create classes using `@dataclass`.
2. How to make objects immutable using `frozen=True`.
3. How to avoid shared mutable defaults using `default_factory`.
4. How to validate objects using `__post_init__()`.
5. How to calculate values using properties.
6. How to convert dataclasses into dictionaries and JSON.
7. How to create modified copies using `replace()`.
8. How to use `slots=True` and `kw_only=True`.
9. How to serialize and rebuild typed events.
10. How event replay can reconstruct an account balance.

## Conclusion

Topic 10 demonstrates how Python dataclasses make applications easier to maintain by reducing boilerplate code and providing useful features for data validation, immutability, serialization, and structured event handling.