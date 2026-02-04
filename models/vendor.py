from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from db.database import Base

class Vendor(Base):
    __tablename__ = "vendors"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    phone = Column(String)
    location = Column(String)
    business_type = Column(String)
   