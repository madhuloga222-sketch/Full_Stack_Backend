from pydantic import BaseModel
from typing import Optional

class ProductCreate(BaseModel):
    name: str
    category: str
    quantity_kg: int
    price_per_kg: float
    market_price_per_kg: float
    quality_grade: str
    farmer_id : int
    image_url: Optional[str] = None   

class ProductUpdate(BaseModel):
    name: str
    category: str
    quantity_kg: int
    price_per_kg: float
    quality_grade: str
    farmer_id : int
    image_url: Optional[str] = None

class ProductResponse(ProductCreate):
    id: int
    name: str
    category: str
    quantity_kg: int
    price_per_kg: float
    quality_grade: str
    farmer_id : int
    image_url: Optional[str] = None

    class Config:
        orm_mode = True