from pydantic import BaseModel

class CartBase(BaseModel):
    product_name: str
    farmer_name: str
    location: str
    quantity_kg: int
    unit_price: float
    # image_url: str | None = None

class CartCreate(CartBase):
    pass

class CartResponse(CartBase):
    id: int
    total_price: float

    # class Config:
    #     orm_mode = True
