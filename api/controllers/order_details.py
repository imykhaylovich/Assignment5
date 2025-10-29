from fastapi import HTTPException, status, Response
from sqlalchemy.orm import Session
from ..models import models, schemas

# CREATE
def create(db: Session, detail: schemas.OrderDetailCreate):
    db_detail = models.OrderDetail(
        order_id=detail.order_id,
        sandwich_id=detail.sandwich_id,
        amount=detail.amount,
    )
    db.add(db_detail)
    db.commit()
    db.refresh(db_detail)
    return db_detail

# READ ALL
def read_all(db: Session):
    return db.query(models.OrderDetail).all()

# READ ONE
def read_one(db: Session, detail_id: int):
    obj = db.query(models.OrderDetail).filter(models.OrderDetail.id == detail_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Order detail not found")
    return obj

# UPDATE (partial)
def update(db: Session, detail_id: int, detail: schemas.OrderDetailUpdate):
    q = db.query(models.OrderDetail).filter(models.OrderDetail.id == detail_id)
    if not q.first():
        raise HTTPException(status_code=404, detail="Order detail not found")
    # Pydantic v2:
    update_data = detail.model_dump(exclude_unset=True)
    # If on Pydantic v1, use: update_data = detail.dict(exclude_unset=True)
    q.update(update_data, synchronize_session=False)
    db.commit()
    return q.first()

# DELETE
def delete(db: Session, detail_id: int):
    q = db.query(models.OrderDetail).filter(models.OrderDetail.id == detail_id)
    if not q.first():
        raise HTTPException(status_code=404, detail="Order detail not found")
    q.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)