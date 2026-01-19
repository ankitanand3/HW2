from app.models.order import Order
from app.validators.discount import discount_codes


def calculate_total(order):
    total = 0  # Start at zero

    for item in order.items:
        total += item.product.price * item.quantity
    if order.discount_code:
        total -= discount_codes[order.discount_code]

    return total
