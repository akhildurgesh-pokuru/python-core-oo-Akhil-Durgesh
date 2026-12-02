from typing import TypedDict, Literal, NotRequired
from typing import get_type_hints, get_origin, get_args


class PaymentEvent(TypedDict):
    event_id: str
    amount: int
    currency: Literal["INR", "USD"]
    metadata: NotRequired[dict[str, str]]


def validate(payload: dict, schema: type) -> list[str]:
    errors = []
    hints = get_type_hints(schema)

    for field, expected in hints.items():

        if field not in payload:
            if field in schema.__required_keys__:
                errors.append(f"{field}: missing required field")
            continue

        value = payload[field]
        origin = get_origin(expected)
        args = get_args(expected)
        
        if origin is Literal:
            if value not in args:
                allowed = ", ".join(map(str, args))
                errors.append(
                    f"{field}: expected one of {allowed}, got {value}"
                )

        elif origin is dict:
            if not isinstance(value, dict):
                errors.append(
                    f"{field}: expected dict, got {type(value).__name__}"
                )
            else:
                key_type, value_type = args

                for k, v in value.items():
                    if not isinstance(k, key_type):
                        errors.append(
                            f"{field}: expected str key, got {type(k).__name__}"
                        )

                    if not isinstance(v, value_type):
                        errors.append(
                            f"{field}[{k}]: expected str, got {type(v).__name__}"
                        )

        elif type(value) is not expected:
            errors.append(
                f"{field}: expected {expected.__name__}, "
                f"got {type(value).__name__}"
            )

    return errors


payload = {
    "event_id": 123,
    "amount": "500",
    "currency": "EUR"
}

print(validate(payload, PaymentEvent))