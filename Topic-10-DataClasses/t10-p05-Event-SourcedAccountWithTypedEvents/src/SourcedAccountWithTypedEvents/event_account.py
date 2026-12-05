from dataclasses import dataclass, asdict


class UnknownEventError(Exception):
    pass


@dataclass(frozen=True, slots=True, kw_only=True)
class Deposited:
    account_id: str
    amount: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Withdrawn:
    account_id: str
    amount: int


# Registry connects event names with their classes
EVENT_REGISTRY = {
    "Deposited": Deposited,
    "Withdrawn": Withdrawn
}


def to_dict(event):
    return {
        "type": type(event).__name__,
        **asdict(event)
    }


def from_dict(data):
    event_type = data.get("type")

    if event_type not in EVENT_REGISTRY:
        raise UnknownEventError(
            f"Unknown event type: {event_type}"
        )

    event_class = EVENT_REGISTRY[event_type]

    event_data = {
        key: value
        for key, value in data.items()
        if key != "type"
    }

    return event_class(**event_data)


def replay(events):
    balance = 0

    for event in events:
        if event.amount <= 0:
            raise ValueError("Event amount must be positive")

        if isinstance(event, Deposited):
            balance += event.amount

        elif isinstance(event, Withdrawn):
            balance -= event.amount

        else:
            raise UnknownEventError(
                f"Unknown event type: {type(event).__name__}"
            )

    return balance


events = [
    Deposited(account_id='A1', amount=500),
    Withdrawn(account_id='A1', amount=200)
]

print(replay(events))

# Serialize events
serialized_events = [to_dict(e) for e in events]
print(serialized_events)

# Rebuild events from dictionaries
rebuilt_events = [
    from_dict(data) for data in serialized_events
]

print(replay(rebuilt_events))