from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from db.database import Base

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, index=True)
    vendor_name = Column(String)
    rating = Column(Integer)  # 1 to 5
    comment = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
