
import pytest
from coupon import apply_coupon, InvalidCouponError


@pytest.mark.parametrize(
    "total, code, expected",
    [
        (1000, "SAVE10", 900.0),
        (1000, "FLAT200", 800.0),
        (150, "FLAT200", 0.0),
    ]
)
def test_valid_coupons(total, code, expected):
    assert apply_coupon(total, code) == expected


def test_invalid_coupon():
    with pytest.raises(InvalidCouponError):
        apply_coupon(1000, "BAD")


def test_negative_cart_total():
    with pytest.raises(ValueError):
        apply_coupon(-100, "SAVE10")
