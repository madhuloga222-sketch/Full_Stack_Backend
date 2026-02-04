from pydantic import BaseModel

class FarmerCreate(BaseModel):
    full_name: str
    email: str
    password: str
    phone: str
    location: str

class FarmerUpdate(BaseModel):
    full_name: str
    phone: str
    location: str

class FarmerResponse(BaseModel):
    id: int
    full_name: str
    email: str
    phone: str
    location: str

 