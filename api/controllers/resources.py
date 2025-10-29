# api/controllers/resources.py
from fastapi import HTTPException, status, Response
from sqlalchemy.orm import Session
from ..models import models, schemas

# CREATE
def create(db: Session, resource: schemas.ResourceCreate):
    db_resource = models.Resource(
        item=resource.item,
        amount=resource.amount,
    )
    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)
    return db_resource

# READ ALL
def read_all(db: Session):
    return db.query(models.Resource).all()

# READ ONE
def read_one(db: Session, resource_id: int):
    obj = db.query(models.Resource).filter(models.Resource.id == resource_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Resource not found")
    return obj

# UPDATE (partial update supported)
def update(db: Session, resource_id: int, resource: schemas.ResourceUpdate):
    q = db.query(models.Resource).filter(models.Resource.id == resource_id)
    if not q.first():
        raise HTTPException(status_code=404, detail="Resource not found")
    # You’re on Pydantic v2 (ConfigDict/from_attributes in schemas) → use model_dump
    update_data = resource.model_dump(exclude_unset=True)
    q.update(update_data, synchronize_session=False)
    db.commit()
    return q.first()

# DELETE
def delete(db: Session, resource_id: int):
    q = db.query(models.Resource).filter(models.Resource.id == resource_id)
    if not q.first():
        raise HTTPException(status_code=404, detail="Resource not found")
    q.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)