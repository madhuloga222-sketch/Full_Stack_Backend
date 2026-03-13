from sqlalchemy import Column, Integer, String, Float, Date
from db.database import Base

class Earnings(Base):
    __tablename__ = "earnings"

    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String, nullable=False)
    buyer_name = Column(String, nullable=False)
    quantity = Column(Float, nullable=False)
    amount = Column(Float, nullable=False)
    status = Column(String, nullable=False)  # Completed / Pending
    date = Column(Date, nullable=False)
