
class LotFullError(Exception):
    pass


class InvalidTicketError(Exception):
    pass


class ParkingLot:
    RATE_PER_HOUR = 30

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Capacity must be positive")

        self.capacity = capacity
        self.tickets = {}
        self.next_ticket_id = 1

    def park(self, plate):
        if len(self.tickets) >= self.capacity:
            raise LotFullError("No free slots")

        ticket_id = self.next_ticket_id
        self.tickets[ticket_id] = plate

        self.next_ticket_id += 1

        return ticket_id

    def leave(self, ticket_id, hours):
        if ticket_id not in self.tickets:
            raise InvalidTicketError("Invalid ticket")

        if hours < 0:
            raise ValueError("Hours cannot be negative")

        del self.tickets[ticket_id]

        fee = hours * self.RATE_PER_HOUR

        return fee

    @property
    def available_slots(self):
        return self.capacity - len(self.tickets)


# Main Program
lot = ParkingLot(2)

try:
    ticket1 = lot.park('TN01AB1234')
    print(ticket1)

    ticket2 = lot.park('TN02CD5678')
    print(ticket2)

    lot.park('TN03EF9999')

except LotFullError as e:
    print(f"LotFullError: {e}")

fee = lot.leave(1, hours=3)
print(fee)

print(lot.available_slots)
