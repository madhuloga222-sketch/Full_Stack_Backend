from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import SessionLocal
from models.earning import Earnings
from schemas.earning import EarningsCreate, EarningsResponse
from dependencies import connect_to_db

router = APIRouter(prefix="/earnings", tags=["Earnings"])

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# GET ALL
@router.get("/", response_model=list[EarningsResponse])
def get_all_earning(db: Session = Depends(connect_to_db)):
    return db.query(Earnings).all()

# GET BY ID
@router.get("/{earning_id}", response_model=EarningsResponse)
def get_earning(earning_id: int, db: Session = Depends(connect_to_db)):
    earning = db.query(Earnings).filter(Earnings.id == earning_id).first()
    if not earning:
        raise HTTPException(status_code=404, detail="Earning not found")
    return earning

# POST
@router.post("/", response_model=EarningsResponse)
def create_earning(data: EarningsCreate, db: Session = Depends(connect_to_db)):
    earning = Earnings(**data.dict())
    db.add(earning)
    db.commit()
    db.refresh(earning)
    return earning

# PUT
@router.put("/{earning_id}", response_model=EarningsResponse)
def update_earning(
    earning_id: int,
    data: EarningsCreate,
    db: Session = Depends(connect_to_db)
):
    earning = db.query(Earnings).filter(Earnings.id == earning_id).first()

    if not earning:
        raise HTTPException(status_code=404, detail="Earning not found")

    earning.farmer_id = data.farmer_id
    earning.product_name = data.product_name
    earning.vendor_name = data.vendor_name
    earning.quantity = data.quantity
    earning.amount = data.amount
    earning.status = data.status

    db.commit()
    db.refresh(earning)
    return earning

# DELETE
@router.delete("/{earning_id}")
def delete_earning(earning_id: int, db: Session = Depends(connect_to_db)):
    earning = db.query(Earnings).filter(Earnings.id == earning_id).first()
    if not earning:
        raise HTTPException(status_code=404, detail="Earning not found")

    db.delete(earning)
    db.commit()
    return {"message": "Earning deleted successfully"}
