from pydantic import BaseModel

class InquiryCreate(BaseModel):
    name: str
    email: str
    phone: str
    quantity_kg: int
    message: str


class InquiryUpdate(BaseModel):
    name: str 
    email: str 
    phone: str
    quantity_kg: int 
    message: str 
