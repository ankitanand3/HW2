import datetime
from typing import List, Optional
from datetime import date
from pydantic import BaseModel, EmailStr, Field, field_validator
from app.models.order_item import OrderItem
from app.validators.discount import discount_codes


class Order(BaseModel):
    customer_email: EmailStr
    order_date: date
    items: List[OrderItem]
    discount_code: Optional[str] = None

    @field_validator('order_date')
    @classmethod
    def validate_order_date(cls, value):
        today_date = date.today()
        if value > today_date:
            raise ValueError('date cant be in the future')
        return value

    @field_validator('discount_code')
    @classmethod
    def validate_discount_code(cls, value):
        if value is None:
            return None
        elif value.upper() in discount_codes:
            return value.upper()
        else:
            raise ValueError('Invalid cupon')


class OrderResponse(Order):
    total_price: float
    

    