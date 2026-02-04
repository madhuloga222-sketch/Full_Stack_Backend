from pydantic import BaseModel

class OrderItemCreate(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    price: int

class OrderItemUpdate(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    price: float