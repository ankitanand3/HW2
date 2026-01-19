from fastapi import APIRouter
from app.models import order
from app.models.order import Order, OrderResponse
from app.validators.calculations import calculate_total

router = APIRouter()


@router.post('/orders')    
def create_order(order: Order):
    total = calculate_total(order)
    order_dict = order.model_dump()
    order_dict["total_price"] = total
    return OrderResponse(**order_dict)