from pydantic import BaseModel

class OrderBase(BaseModel):
    order_number: str
    farmer_id: int
    vendor_name: str
    total_price: int
    status: str

class OrderCreate(OrderBase):
    pass

class OrderUpdate(BaseModel):
    status: str

class OrderResponse(OrderBase):
    id: int

class Config:
    from_attributes = True
