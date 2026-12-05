
# Parking Lot Management System

## Problem Statement
Create a parking lot management system that manages
parking slots and vehicle tickets.

The parking charge is Rs. 30 per hour.

## Features
- Set parking lot capacity.
- Park vehicles using their number plates.
- Generate unique ticket IDs.
- Prevent parking when all slots are occupied.
- Calculate parking fees when vehicles leave.
- Track available parking slots.
- Handle invalid tickets using custom exceptions.

## Concepts Used
- Classes and Objects
- Constructors
- Dictionaries
- Custom Exceptions
- @property
- Encapsulation
- State Management

## Custom Exceptions
1. LotFullError: Raised when no parking slots are available.
2. InvalidTicketError: Raised when an unknown ticket is used.

## How to Run
Save the code as parking_lot.py.

Run:
```bash
python parking_lot.py
```

## Sample Input
```python
lot = ParkingLot(2)

lot.park('TN01AB1234')
lot.park('TN02CD5678')
lot.park('TN03EF9999')

lot.leave(1, hours=3)

print(lot.available_slots)
```

## Sample Output
```text
1
2
LotFullError: No free slots
90
1
```

## Expected Result
- First vehicle gets ticket ID 1.
- Second vehicle gets ticket ID 2.
- Third vehicle is rejected because the parking lot is full.
- First vehicle pays Rs. 90 for 3 hours.
- One parking slot becomes available.

## Important Notes
Ticket IDs increase automatically.

The available_slots property is read-only.

Parking fee = Number of hours × Rs. 30.
