from app.models.product import Product
from pydantic import BaseModel, Field

class OrderItem(BaseModel):
    product: Product
    quantity: int = Field(ge=1, le=100)