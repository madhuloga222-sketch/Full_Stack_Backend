from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import SessionLocal
from models.review import Review
from schemas.review import ReviewCreate, ReviewResponse
from dependencies import connect_to_db

router = APIRouter(prefix="/reviews", tags=["Reviews"])

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# GET ALL REVIEWS
@router.get("/", response_model=list[ReviewResponse])
def get_all_reviews(db: Session = Depends(connect_to_db)):
    return db.query(Review).order_by(Review.created_at.desc()).all()

# GET REVIEW BY ID
@router.get("/{review_id}", response_model=ReviewResponse)
def get_review(review_id: int, db: Session = Depends(connect_to_db)):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review

# POST REVIEW
@router.post("/", response_model=ReviewResponse)
def create_review(data: ReviewCreate, db: Session = Depends(connect_to_db)):
    review = Review(**data.dict())
    db.add(review)
    db.commit()
    db.refresh(review)
    return review

# PUT REVIEW (Farmer-style update)
@router.put("/{review_id}", response_model=ReviewResponse)
def update_review(review_id: int, data: ReviewCreate, db: Session = Depends(connect_to_db)):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    review.farmer_id = data.farmer_id
    review.vendor_name = data.vendor_name
    review.rating = data.rating
    review.comment = data.comment

    db.commit()
    db.refresh(review)
    return review

# DELETE REVIEW
@router.delete("/{review_id}")
def delete_review(review_id: int, db: Session = Depends(connect_to_db)):
    review = db.query(Review).filter(Review.id == review_id).first()
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    db.delete(review)
    db.commit()
    return {"message": "Review deleted successfully"}
