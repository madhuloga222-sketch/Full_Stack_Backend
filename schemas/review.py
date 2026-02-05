from datetime import datetime
from pydantic import BaseModel, Field

class ReviewBase(BaseModel):
    farmer_id: int
    vendor_name: str
    rating: int = Field(ge=1, le=5)
    comment: str

class ReviewCreate(ReviewBase):
    pass

class ReviewResponse(ReviewBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
