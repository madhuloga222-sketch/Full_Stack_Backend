from sqlalchemy import Column, Integer, String, Float
from db.database import Base

class CartItem(Base):
    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String, nullable=False)
    farmer_name = Column(String, nullable=False)
    location = Column(String, nullable=False)
    quantity_kg = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    total_price = Column(Float, nullable=False)
    # image_url = Column(String, nullable=True)
