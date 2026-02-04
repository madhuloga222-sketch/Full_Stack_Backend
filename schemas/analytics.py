# from pydantic import BaseModel

# class AnalyticsBase(BaseModel):
#     total_sales: float
#     products_listed: int
#     customer_rating: float
#     avg_payment_time: int

# class AnalyticsCreate(AnalyticsBase):
#     pass

# class AnalyticsResponse(AnalyticsBase):
#     id: int

#     class Config:
#         from_attributes = True

# schemas/analytics.py
from pydantic import BaseModel

class AnalyticsCreate(BaseModel):
    total_sales: float
    products_listed: int
    customer_rating: float
    avg_payment_time: int

# class AnalyticsUpdate(BaseModel):
#     total_sales: float
#     products_listed: int
#     customer_rating: float
#     avg_payment_time: int

class AnalyticsResponse(AnalyticsCreate):
    id: int

class Config:
    from_attributes = True
