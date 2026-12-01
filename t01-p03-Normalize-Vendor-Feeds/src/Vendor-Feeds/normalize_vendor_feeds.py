
from decimal import Decimal

def normalize_price(value: int | float | str | None) -> Decimal | None:
    if value == None:
        return None
    
    if type(value) not in (int, float, str):
        raise TypeError("Unsupported Data type")
    
    value = str(value).replace(" ","").replace(",","")

    return Decimal(value).quantize(Decimal("0.01"))

prices = [499, 499.5, '1,299.00', ' 79 ', None]

result = [normalize_price(price) for price in prices]

print(result)