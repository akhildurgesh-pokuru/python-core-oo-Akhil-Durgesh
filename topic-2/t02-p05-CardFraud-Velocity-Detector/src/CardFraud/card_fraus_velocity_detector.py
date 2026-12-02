
from collections import defaultdict, deque

transactions = [
    ('T1', 'C1', 'D1', 0),
    ('T2', 'C1', 'D1', 10),
    ('T3', 'C1', 'D1', 20),
    ('T4', 'C1', 'D1', 30),
    ('T5', 'C2', 'D1', 35),
    ('T6', 'C2', 'D2', 100),
    ('T7', 'C2', 'D3', 200)
]

# Store transactions for each card
velocity = defaultdict(deque)

# Store device usage for each card
devices = defaultdict(deque)

# Store device frequency
device_count = defaultdict(lambda: defaultdict(int))

# Store alerts
alerts = []

# Track cards already flagged for each rule
velocity_flagged = set()
device_flagged = set()

# Process transactions in timestamp order
transactions.sort(key=lambda x: x[3])

for txn_id, card, device, timestamp in transactions:

    # Rule 1: More than 3 transactions within 60 seconds

    q = velocity[card]

    while q and timestamp - q[0] > 60:
        q.popleft()

    q.append(timestamp)

    if len(q) > 3 and card not in velocity_flagged:
        alerts.append((txn_id, "VELOCITY"))
        velocity_flagged.add(card)

    # Rule 2: 3 or more distinct devices within 10 minutes

    dq = devices[card]

    while dq and timestamp - dq[0][0] > 600:
        old_time, old_device = dq.popleft()
        device_count[card][old_device] -= 1

        if device_count[card][old_device] == 0:
            del device_count[card][old_device]

    dq.append((timestamp, device))
    device_count[card][device] += 1

    if len(device_count[card]) >= 3 and card not in device_flagged:
        alerts.append((txn_id, "DEVICE_HOPPING"))
        device_flagged.add(card)

print(alerts)
