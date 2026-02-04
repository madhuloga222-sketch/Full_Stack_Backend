from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db.database import get_db
from models.vendor import Vendor
from schemas.vendor import VendorCreate, VendorUpdate, VendorResponse
import hashlib

router = APIRouter(prefix="/vendors", tags=["Vendors"])

@router.get("/", response_model=list[VendorResponse])
def get_all_vendors(db: Session = Depends(get_db)):
    return db.query(Vendor).all()

@router.get("/{vendor_id}", response_model=VendorResponse)
def get_vendor(vendor_id: int, db: Session = Depends(get_db)):
    return db.query(Vendor).filter(Vendor.id == vendor_id).first()

@router.post("/", response_model=VendorResponse)
def create_vendor(data: VendorCreate, db: Session = Depends(get_db)):
    vendor = Vendor(
        full_name=data.full_name,
        email=data.email,
        password=data.password,   
        phone=data.phone,
        location=data.location,
        business_type=data.business_type
    )
    db.add(vendor)
    db.commit()
    db.refresh(vendor)
    return vendor


@router.put("/{vendor_id}", response_model=VendorResponse)
def update_vendor(vendor_id: int, data: VendorUpdate, db: Session = Depends(get_db)):
    vendor = db.query(Vendor).filter(Vendor.id == vendor_id).first()
    vendor.full_name = data.full_name
    vendor.phone = data.phone
    vendor.location = data.location
    vendor.business_type = data.business_type
    db.commit()
    return vendor

from fastapi import HTTPException

@router.delete("/{vendor_id}")
def delete_vendor(vendor_id: int, db: Session = Depends(get_db)):
    vendor = db.query(Vendor).filter(Vendor.id == vendor_id).first()

    if not vendor:
        raise HTTPException(status_code=404, detail="Vendor not found")

    db.delete(vendor)
    db.commit()
    return {"message": "Vendor deleted successfully"}
