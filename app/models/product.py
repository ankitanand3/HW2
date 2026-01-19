from pydantic import BaseModel, Field

class Product(BaseModel):
    name: str = Field(...)
    price: float = Field(..., gt=0)




    