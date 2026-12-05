# 12.3 Testing a Payment Service with a Mocked Gateway

## Objective
Test a payment service without connecting to a real payment gateway or making network requests.

## Problem Description
A payment service communicates with an external gateway. Real gateway calls can be slow, unreliable, and may create actual charges. Tests should use a mock gateway instead.

## Files
- `payment_service.py` — Payment service implementation.
- `test_payment_service.py` — Automated tests.

## Concepts Used
- `unittest.mock.Mock`
- `return_value`
- `side_effect`
- `assert_called_once_with()`
- `assert_has_calls()`
- `call_count`
- `pytest.fixture`
- `monkeypatch`
- Network blocking

## Implementation

The `PaymentService` class accepts a gateway object.

Its `pay(amount, token)` method:
1. Calls the gateway's `charge()` method.
2. Returns `PAID` when the gateway reports success.
3. Retries up to three times when `GatewayTimeout` occurs.
4. Returns `FAILED` after three unsuccessful attempts.

The tests use `Mock()` to simulate gateway responses and timeout exceptions.

An automatic pytest fixture blocks socket connections during tests.

## Sample Input

```python
gateway.charge.return_value = {"status": "ok"}

service.pay(500, "tok_123")
```

## Sample Output

```text
'PAID'
```

For three timeout attempts:

```text
'FAILED'
```

## Tests Included
1. Successful payment and one gateway call.
2. Timeout and exactly three gateway calls.
3. Failed gateway response.

## How to Run

```bash
pytest -v test_payment_service.py
```

## Expected Test Result

```text
3 passed
```

## Learning Outcome
Learned how to mock external services, simulate failures, verify function calls, retry failed operations, and prevent network access during tests.