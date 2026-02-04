from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.sql import func
from db.database import Base

class Inquiry(Base):
    __tablename__ = "inquiries"

    farmer_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    quantity_kg = Column(Integer, nullable=False)
    message = Column(String, nullable=True)