# Factory function to apply percentage discount
def percent_off(pct):
    def discount(price):
        return price - (price * pct / 100)
    return discount


# Factory function to subtract a fixed amount
def flat_off(amount):
    def discount(price):
        return price - amount
    return discount


# Factory function to ensure the price does not go below a minimum
def min_price(floor):
    def discount(price):
        return max(price, floor)
    return discount


# Apply discount rules in the given order
def apply_discounts(price, rules):
    for rule in rules:
        price = rule(price)

    return round(price, 2)


# Sample inputs
result1 = apply_discounts(
    2000.0,
    [percent_off(10), flat_off(100), min_price(500)]
)

result2 = apply_discounts(
    550.0,
    [percent_off(10), flat_off(100), min_price(500)]
)

print(result1)
print(result2)