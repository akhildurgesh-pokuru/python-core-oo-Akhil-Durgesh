# Checks whether the requested quantity is available.
# Returns True if sufficient stock is available.

def check_stock(available_stock, required_quantity):
    return available_stock >= required_quantity


# Reduces stock after a successful purchase.
def update_stock(available_stock, purchased_quantity):
    if purchased_quantity > available_stock:
        raise ValueError("Insufficient stock")

    return available_stock - purchased_quantity