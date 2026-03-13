from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from db.database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    quantity_kg = Column(Integer, nullable=False)
    price_per_kg = Column(Float, nullable=False)
    market_price_per_kg = Column(Float, nullable=False)
    quality_grade = Column(String, nullable=False)
    farmer_id = Column(Integer, ForeignKey("farmers.id"))
    image_url = Column(String, nullable=True)