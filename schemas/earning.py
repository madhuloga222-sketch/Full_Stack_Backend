from pydantic import BaseModel
from datetime import date

class EarningsBase(BaseModel):
    product_name: str
    buyer_name: str
    quantity: float
    amount: float
    status: str
    date: date

class EarningsCreate(EarningsBase):
    pass

class EarningsResponse(EarningsBase):
    id: int

    class Config:
        orm_mode = True
