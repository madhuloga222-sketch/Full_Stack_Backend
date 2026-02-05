from datetime import datetime
from pydantic import BaseModel

class EarningsBase(BaseModel):
    farmer_id: int
    product_name: str
    vendor_name: str
    quantity: str
    amount: float
    status: str

class EarningsCreate(EarningsBase):
    pass

class EarningsResponse(EarningsBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
