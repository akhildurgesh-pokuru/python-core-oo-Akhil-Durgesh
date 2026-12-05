from dataclasses import dataclass, FrozenInstanceError


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: float


items = [
    Product('P3', 'Mouse', 499),
    Product('P1', 'Keyboard', 1299),
    Product('P2', 'Cable', 99)
]

# Sort products by price
sorted_items = sorted(items, key=lambda p: p.price)

print([p.name for p in sorted_items])

# Try modifying a frozen object
try:
    items[0].price = 1
except FrozenInstanceError as e:
    print(f"FrozenInstanceError: {e}")