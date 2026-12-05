# 10.2 Patient Record with Safe Defaults

## Objective
Create a Patient dataclass with a separate empty allergy list for every patient.

## Problem Description
A clinic system stores patient names, ages, and allergies. Using a shared mutable default list can accidentally share one patient's allergies with another patient.

## Concepts Used
- `@dataclass`
- `field()`
- `default_factory`
- Mutable default values

## Implementation
The `Patient` class contains:
- `name`: Patient name.
- `age`: Patient age.
- `allergies`: List of allergies.

The following declaration creates a separate list for each patient:

```python
allergies: list = field(default_factory=list)
```

When a new patient is created, the allergy list starts empty.

## Sample Input

```python
p1 = Patient('Asha', 34)
p1.allergies.append('penicillin')

p2 = Patient('Ravi', 41)

print(p1)
print(p2.allergies)
```

## Sample Output

```text
Patient(name='Asha', age=34, allergies=['penicillin'])
[]
```

## How to Run

```bash
python patient_record.py
```

## Learning Outcome
Learned how to avoid shared mutable defaults using `field(default_factory=list)`.