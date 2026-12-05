# 10.5 Event-Sourced Account with Typed Events

## Objective
Create immutable account events and serialize and deserialize them using a type registry.

## Problem Description
A banking system stores every account transaction as an event. The account balance can be reconstructed by replaying deposit and withdrawal events.

## Concepts Used
- `@dataclass`
- `frozen=True`
- `slots=True`
- `kw_only=True`
- `asdict()`
- Event sourcing
- Serialization and deserialization
- Custom exceptions

## Implementation

Two event classes are created:

**Deposited**
- `account_id`: Account identification.
- `amount`: Amount deposited.

**Withdrawn**
- `account_id`: Account identification.
- `amount`: Amount withdrawn.

Both classes use:

```python
@dataclass(frozen=True, slots=True, kw_only=True)
```

**to_dict()**
- Converts an event into a dictionary.
- Adds the event type to identify its class.

**from_dict()**
- Uses a registry to identify the correct event class.
- Rebuilds the event object from dictionary data.
- Raises `UnknownEventError` for unknown event types.

**replay()**
- Processes events in order.
- Adds deposits to the balance.
- Subtracts withdrawals from the balance.

## Sample Input

```python
events = [
    Deposited(account_id='A1', amount=500),
    Withdrawn(account_id='A1', amount=200)
]

print(replay(events))
print([to_dict(e) for e in events])
```

## Sample Output

```text
300
[{'type': 'Deposited', 'account_id': 'A1', 'amount': 500}, {'type': 'Withdrawn', 'account_id': 'A1', 'amount': 200}]
```

## How to Run

```bash
python event_account.py
```

## Learning Outcome
Learned how immutable dataclasses can represent account events, how to serialize and rebuild events, and how event replay reconstructs account balances.