from app.validators.discount import discount_codes

from app.models.product import Product
from app.models.order_item import OrderItem
from app.models.order import Order
from app.validators.calculations import calculate_total

# Create test data
test_order = Order(
    customer_email="test@example.com",
    order_date="2026-01-15",
    discount_code="LELO20",
    items=[
        OrderItem(product=Product(name="Laptop", price=1000), quantity=2),
        OrderItem(product=Product(name="Mouse", price=50), quantity=3)
    ]
)

  # Call the function
calculate_total(test_order)

def calculate_total(order):
    # Step 1: Print each item to understand the data
    for item in order:
        price = item.product.price
        quantity = item.quantity
        print(f"Price: {price}, Quantity: {quantity}")

        print(item)