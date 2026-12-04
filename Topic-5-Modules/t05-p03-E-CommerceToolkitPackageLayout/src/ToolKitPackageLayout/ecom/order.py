# Calculates the final order amount after discount and GST.
# Uses relative imports to access pricing functions.

from .pricing.tax import gst
from .pricing.discount import apply_discount


def calculate_total(items, gst_rate=0.18, discount_rate=0.0):
    subtotal = sum(items)

    discounted_amount = apply_discount(subtotal, discount_rate)

    tax_amount = gst(discounted_amount, gst_rate)

    return discounted_amount + tax_amount