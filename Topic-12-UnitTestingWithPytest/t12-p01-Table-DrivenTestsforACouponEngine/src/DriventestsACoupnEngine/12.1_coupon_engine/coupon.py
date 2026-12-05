
class InvalidCouponError(Exception):
    pass


def apply_coupon(total, code):
    if total < 0:
        raise ValueError("Cart total cannot be negative")

    if code == "SAVE10":
        return float(total * 0.90)

    elif code == "FLAT200":
        return float(max(0, total - 200))

    else:
        raise InvalidCouponError("Invalid coupon code")
