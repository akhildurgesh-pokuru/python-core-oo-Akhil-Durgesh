# 11.5 Order Fulfillment with Rollback of Completed Steps

## Objective
Implement a Saga runner that compensates completed business operations when a later operation fails.

## Problem Description
An order fulfilment process contains three operations:
1. Reserve stock.
2. Charge the customer's card.
3. Create a shipment.

If shipment creation fails, the system must refund the customer and release the reserved stock.

## Concepts Used
- Saga pattern
- Action functions
- Compensation functions
- `try` and `except`
- Reverse-order rollback
- Failure logging

## Implementation
Each step contains:
- A step name.
- An action function.
- A compensation function.

The `run_saga(steps)` function:
1. Executes each action in order.
2. Records successful operations.
3. Stops when an action fails.
4. Runs compensation functions for completed operations in reverse order.
5. Continues rollback even if one compensation fails.
6. Returns a log of successful and failed operations.

## Sample Input

```python
steps = [
    ("reserve_stock", ok, release_stock),
    ("charge_card", ok, refund),
    ("create_shipment", fail, lambda: None)
]

run_saga(steps)
```

## Sample Output

```text
[
    'reserve_stock:ok',
    'charge_card:ok',
    'create_shipment:FAILED',
    'refund:ok',
    'release_stock:ok'
]
```

## How to Run

```bash
python order_saga.py
```

## Learning Outcome
Learned how compensating transactions work and how the Saga pattern handles failures across distributed business operations.