from sqlalchemy import Column, Integer, Float, DateTime
from sqlalchemy.sql import func
from db.database import Base

class Analytics(Base):
    __tablename__ = "analytics"

    id = Column(Integer, primary_key=True, index=True)
    total_sales = Column(Float, nullable=False)
    products_listed = Column(Integer, nullable=False)
    customer_rating = Column(Float, nullable=False)
    avg_payment_time = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())