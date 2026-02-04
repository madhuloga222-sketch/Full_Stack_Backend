from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.database import get_db
from models.inquiry import Inquiry
from schemas.inquiry import InquiryCreate, InquiryUpdate

router = APIRouter(prefix="/inquiries", tags=["Inquiries"])

@router.get("/")
def get_all_inquiries(db: Session = Depends(get_db)):
    return db.query(Inquiry).all()

@router.get("/{farmer_id}")
def get_inquiry_by_id(farmer_id: int, db: Session = Depends(get_db)):
    inquiry = db.query(Inquiry).filter(Inquiry.farmer_id == farmer_id).first()

    if not inquiry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inquiry not found"
        )

    return inquiry

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_inquiry(inquiry: InquiryCreate, db: Session = Depends(get_db)):
    new_inquiry = Inquiry(**inquiry.dict())
    db.add(new_inquiry)
    db.commit()
    db.refresh(new_inquiry)
    return new_inquiry

# @router.put("/{farmer_id}")
# def update_inquiry(
#     farmer_id: int,
#     inquiry_update: InquiryUpdate,
#     db: Session = Depends(get_db)
# ):
#     inquiry = db.query(Inquiry).filter(Inquiry.farmer_id == farmer_id).first()

#     if not inquiry:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Inquiry not found"
#         )

#     for key, value in inquiry_update.dict(exclude_unset=True).items():
#         setattr(inquiry, key, value)

#     db.commit()
#     db.refresh(inquiry)
#     return {
#         "message": "Inquiry updated successfully",
#         "data": inquiry
#     }

@router.delete("/{farmer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_inquiry(farmer_id: int, db: Session = Depends(get_db)):
    inquiry = db.query(Inquiry).filter(Inquiry.farmer_id == farmer_id).first()

    if not inquiry:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Inquiry not found"
        )

    db.delete(inquiry)
    db.commit()
