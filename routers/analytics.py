from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.analytics import Analytics
from schemas.analytics import AnalyticsCreate, AnalyticsResponse
from db.database import get_db

router = APIRouter(prefix="/analytics",tags=["Analytics"])

@router.get("/analytics/", response_model=list[AnalyticsResponse])
def get_all_analytics(db: Session = Depends(get_db)):
    return db.query(Analytics).all()

# @router.get("/analytics/{analytics_id}", response_model=AnalyticsResponse)
# def get_analytics_by_id(analytics_id: int, db: Session = Depends(get_db)):
#     analytics = db.query(Analytics).filter(Analytics.id == analytics_id).first()
#     if not analytics:
#         raise HTTPException(status_code=404, detail="Analytics not found")
#     return analytics

@router.get("/{analytics_id}", response_model=AnalyticsResponse)
def get_analytics(analytics_id: int, db: Session = Depends(get_db)):
    return db.query(Analytics).filter(Analytics.id == analytics_id).first()

@router.post("/", response_model=AnalyticsResponse)
def create_analytics(data: AnalyticsCreate, db: Session = Depends(get_db)):
    analytics = Analytics(
        total_sales=data.total_sales,
        products_listed=data.products_listed,
        customer_rating=data.customer_rating,
        avg_payment_time=data.avg_payment_time
    )
    db.add(analytics)
    db.commit()
    db.refresh(analytics)
    return analytics

@router.delete("/analytics/{analytics_id}")
def delete_analytics(analytics_id: int, db: Session = Depends(get_db)):
    analytics = db.query(Analytics).filter(Analytics.id == analytics_id).first()
    if not analytics:
        raise HTTPException(status_code=404, detail="Analytics not found")

    db.delete(analytics)
    db.commit()
    return {"message": "Analytics deleted successfully"}