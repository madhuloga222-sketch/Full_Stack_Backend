from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from db.database import Base

class Earnings(Base):
    __tablename__ = "earnings"

    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, index=True)
    product_name = Column(String)
    vendor_name = Column(String)
    quantity = Column(String)
    amount = Column(Float)
    status = Column(String)  # completed / pending
    created_at = Column(DateTime, default=datetime.utcnow)
