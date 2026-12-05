# 11.3 Consistent API Error Responses

## Objective
Create a common API error response format using an exception hierarchy.

## Problem Description
An API should not expose internal database or password information to clients. All endpoints should return errors in a consistent format.

## Concepts Used
- Exception inheritance
- Custom exceptions
- `AppError`
- `raise ... from`
- `__cause__`
- Logging
- HTTP status codes

## Implementation

The program creates three exception classes:

- `AppError`: Base application exception.
- `UserNotFound`: Returns HTTP status 404.
- `ServiceUnavailable`: Returns HTTP status 503.

The `to_response(exc)` function returns a tuple containing the HTTP status and a standard error body.

A simulated `TimeoutError` is wrapped using:

```python
raise ServiceUnavailable("orders") from exc
```

The original cause is logged internally but never included in the API response.

Unknown exceptions return a generic HTTP 500 response.

## Sample Input

```python
to_response(UserNotFound(42))

try:
    call_orders_service()
except ServiceUnavailable as e:
    print(to_response(e))

to_response(ValueError("db password is x"))
```

## Sample Output

```text
(404, {'error': {'code': 'USER_NOT_FOUND', 'message': 'User 42 not found'}})
(503, {'error': {'code': 'SERVICE_UNAVAILABLE', 'message': 'orders is unavailable'}})
(500, {'error': {'code': 'INTERNAL', 'message': 'Internal server error'}})
```

## How to Run

```bash
python api_error_handler.py
```

## Learning Outcome
Learned exception hierarchies, exception chaining, logging, and secure API error handling without exposing internal details.