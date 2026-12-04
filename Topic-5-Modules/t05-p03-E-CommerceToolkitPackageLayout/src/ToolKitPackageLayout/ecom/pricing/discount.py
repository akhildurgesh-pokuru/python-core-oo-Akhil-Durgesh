# Calculates the discount amount based on a percentage.
# Returns the price after applying the discount.

def apply_discount(amount, discount_rate):
    discount = amount * discount_rate
    return amount - discount