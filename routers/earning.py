from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import SessionLocal
from db.database import get_db
from schemas.earning import EarningsResponse, EarningsCreate

router = APIRouter(prefix="/earnings", tags=["Earnings"])

@router.get("/", response_model=list[EarningsResponse])
def get_earnings(db: Session = Depends(get_db)):
    return db.query(models.Earnings).all()

@router.get("/{earning_id}", response_model=EarningsResponse)
def get_earning(earning_id: int, db: Session = Depends(get_db)):
    earning = db.query(models.Earnings).filter(models.Earnings.id == earning_id).first()
    if not earning:
        raise HTTPException(status_code=404, detail="Earning not found")
    return earning

@router.post("/", response_model=EarningsResponse)
def create_earning(data:EarningsCreate, db: Session = Depends(get_db)):
    
    earning = models.Earnings(
        product_name = data.product_name,
        buyer_name   = data.buyer_name,
        quantity     = data.quantity,
        amount       = data.amount,
        status       = data.status,
        date         = data.date
    )

    db.add(earning)
    db.commit()
    db.refresh(earning)

    return earning

@router.put("/{earning_id}", response_model=EarningsResponse)
def update_earning(earning_id: int, data:EarningsCreate, db: Session = Depends(get_db)):
    
    earning = db.query(models.Earnings).filter(models.Earnings.id == earning_id).first()
    
    if not earning:
        raise HTTPException(status_code=404, detail="Earning not found")

    earning.product_name = data.product_name
    earning.buyer_name   = data.buyer_name
    earning.quantity     = data.quantity
    earning.amount       = data.amount
    earning.status       = data.status
    earning.date         = data.date

    db.commit()
    db.refresh(earning)

    return earning

@router.delete("/{earning_id}")
def delete_earning(earning_id: int, db: Session = Depends(get_db)):

    earning = db.query(models.Earnings).filter(models.Earnings.id == earning_id).first()
    
    if not earning:
        raise HTTPException(status_code=404, detail="Earning not found")
    
    db.delete(earning)
    db.commit()

    return {"message": "Earning deleted successfully"}
