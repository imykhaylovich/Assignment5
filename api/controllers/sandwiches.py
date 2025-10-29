from fastapi import HTTPException, status, Response
from sqlalchemy.orm import Session
from ..models import models, schemas

# CREATE
def create(db: Session, sandwich: "schemas.SandwichCreate"):
    db_sandwich = models.Sandwich(
        sandwich_name=sandwich.sandwich_name,
        price=sandwich.price
    )
    db.add(db_sandwich)
    db.commit()
    db.refresh(db_sandwich)
    return db_sandwich

# READ ALL
def read_all(db: Session):
    return db.query(models.Sandwich).all()

# READ ONE
def read_one(db: Session, sandwich_id: int):
    obj = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Sandwich not found")
    return obj

# UPDATE
def update(db: Session, sandwich_id: int, sandwich: "schemas.SandwichUpdate"):
    q = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)
    if not q.first():
        raise HTTPException(status_code=404, detail="Sandwich not found")
    update_data = sandwich.model_dump(exclude_unset=True)
    q.update(update_data, synchronize_session=False)
    db.commit()
    return q.first()

# DELETE
def delete(db: Session, sandwich_id: int):
    q = db.query(models.Sandwich).filter(models.Sandwich.id == sandwich_id)
    if not q.first():
        raise HTTPException(status_code=404, detail="Sandwich not found")
    q.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)