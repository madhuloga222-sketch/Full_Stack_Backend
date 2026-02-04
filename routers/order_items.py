from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from db.database import get_db
from models.order_items import OrderItem
from schemas.order_items import OrderItemCreate, OrderItemUpdate

router = APIRouter(prefix="/items", tags=["Order Items"])

@router.get("/")
def get_all_order_items(db: Session = Depends(get_db)):
    return db.query(OrderItem).all()

@router.get("/{id}")
def get_order_item_by_id(id: int, db: Session = Depends(get_db)):
    item = db.query(OrderItem).filter(OrderItem.id == id).first()

    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order item not found"
        )
    return item

@router.post("/")
def create_order_item(item: OrderItemCreate, db: Session = Depends(get_db)):
    new_item = OrderItem(
        order_id=item.order_id,
        product_id=item.product_id,
        quantity=item.quantity,
        price=item.price
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@router.put("/{id}")
def update_order_item(id: int, item: OrderItemUpdate, db: Session = Depends(get_db)):
    existing_item = db.query(OrderItem).filter(OrderItem.id == id).first()

    if not existing_item:raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Order item not found")
    # existing_item.order_id = item.order_id
    # existing_item.product_id = item.product_id
    existing_item.quantity = item.quantity
    existing_item.price = item.price

    db.commit()
    db.refresh(existing_item)
    return existing_item

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order_item(id: int, db: Session = Depends(get_db)):
    item = db.query(OrderItem).filter(OrderItem.id == id).first()

    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order item not found"
        )

    db.delete(item)
    db.commit()
    return

