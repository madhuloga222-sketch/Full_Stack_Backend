from fastapi import APIRouter, Depends,  HTTPException
from sqlalchemy.orm import Session
from db.database import get_db
from models.farmer import Farmer
from schemas.farmer import FarmerCreate, FarmerUpdate, FarmerResponse
from models.order import Order


router = APIRouter(prefix="/farmers", tags=["Farmers"])

@router.get("/", response_model=list[FarmerResponse])
def get_all_farmers(db: Session = Depends(get_db)):
    return db.query(Farmer).all()
    
@router.get("/{farmer_id}", response_model=FarmerResponse)
def get_farmer(farmer_id: int, db: Session = Depends(get_db)):
    return db.query(Farmer).filter(Farmer.id == farmer_id).first()

@router.post("/", response_model=FarmerResponse)
def create_farmer(data: FarmerCreate, db: Session = Depends(get_db)):
    farmer = Farmer(
        full_name=data.full_name,
        email=data.email,
        password=data.password,  
        phone=data.phone,
        location=data.location
    )
    db.add(farmer)
    db.commit()
    db.refresh(farmer)
    return farmer

@router.put("/{farmer_id}", response_model=FarmerResponse)
def update_farmer(farmer_id: int, data: FarmerUpdate, db: Session = Depends(get_db)):
    farmer = db.query(Farmer).filter(Farmer.id == farmer_id).first()
    farmer.full_name = data.full_name
    farmer.phone = data.phone
    farmer.location = data.location
    db.commit()
    return farmer

@router.delete("/{farmer_id}")
def delete_farmer(farmer_id: int, db: Session = Depends(get_db)):
    farmer = db.query(Farmer).filter(Farmer.id == farmer_id).first()
    
    if not farmer:
        raise HTTPException(status_code=404, detail="Farmer not found")
    
    db.delete(farmer)
    db.commit()
    return {"message": "Farmer deleted successfully"}

