from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    category: str
    quantity_kg: int
    price_per_kg: float
    market_price_per_kg: float
    quality_grade: str
    farmer_id : int

class ProductUpdate(BaseModel):
    name: str
    category: str
    quantity_kg: int
    price_per_kg: float
    quality_grade: str
    farmer_id : int

class ProductResponse(ProductCreate):
    id: int
    name: str
    category: str
    quantity_kg: int
    price_per_kg: float
    quality_grade: str
    farmer_id : int

    class Config:
        orm_mode = True

