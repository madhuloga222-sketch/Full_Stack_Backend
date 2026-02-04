from pydantic import BaseModel

class VendorCreate(BaseModel):
    full_name: str
    email: str
    password: str
    phone: str
    location: str
    business_type: str

class VendorUpdate(BaseModel):
    full_name: str
    phone: str
    location: str
    business_type: str

class VendorResponse(BaseModel):
    id: int
    full_name: str
    email: str
    phone: str
    location: str
    business_type: str