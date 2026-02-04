from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from db.database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    order_number = Column(String, unique=True, nullable=False)
    vendor_name = Column(String, nullable=False) 
    farmer_id = Column(Integer, ForeignKey("farmers.id"), nullable=False)
    total_price = Column(Integer, nullable=False)
    status = Column(String, default="pending")
