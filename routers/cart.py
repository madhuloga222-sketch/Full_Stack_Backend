from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from db.database import SessionLocal
from models.cart import CartItem
from schemas.cart import CartCreate, CartResponse
from dependencies import connect_to_db

router = APIRouter(prefix="/cart", tags=["Cart"])

@router.get("/", response_model=list[CartResponse])
def get_cart_items(db: Session = Depends(connect_to_db)):
    return db.query(CartItem).all()

@router.get("/{item_id}", response_model=CartResponse)
def get_cart_item(item_id: int, db: Session = Depends(connect_to_db)):
    item = db.query(CartItem).filter(CartItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")
    return item

@router.post("/", response_model=CartResponse)
def add_to_cart(item: CartCreate, db: Session = Depends(connect_to_db)):
    total_price = item.quantity_kg * item.unit_price

    cart_item = CartItem(
        **item.dict(),
        total_price=total_price
    )

    db.add(cart_item)
    db.commit()
    db.refresh(cart_item)
    return cart_item

@router.delete("/{item_id}")
def delete_cart_item(item_id: int, db: Session = Depends(connect_to_db)):
    item = db.query(CartItem).filter(CartItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    db.delete(item)
    db.commit()
    return {"message": "Item removed from cart"}
