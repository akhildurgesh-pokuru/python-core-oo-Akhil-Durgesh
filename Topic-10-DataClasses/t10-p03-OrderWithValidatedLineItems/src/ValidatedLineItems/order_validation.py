from dataclasses import dataclass


@dataclass
class LineItem:
    sku: str
    qty: int
    unit_price: float

    def __post_init__(self):
        if self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")

        if self.unit_price < 0:
            raise ValueError(f"price must not be negative for sku {self.sku}")


@dataclass
class Order:
    order_id: str
    items: list

    @property
    def total(self):
        return sum(item.qty * item.unit_price for item in self.items)


order = Order(
    'O1',
    [
        LineItem('P1', 2, 499.0),
        LineItem('P2', 1, 150.0)
    ]
)

print(order.total)

try:
    invalid_order = Order(
        'O2',
        [LineItem('P2', 0, 150.0)]
    )
except ValueError as e:
    print(f"ValueError: {e}")