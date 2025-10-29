
from fastapi import HTTPException, status, Response
from sqlalchemy.orm import Session
from ..models import models, schemas

# CREATE
def create(db: Session, recipe: schemas.RecipeCreate):
    db_recipe = models.Recipe(
        sandwich_id=recipe.sandwich_id,
        resource_id=recipe.resource_id,
        amount=recipe.amount,
    )
    db.add(db_recipe)
    db.commit()
    db.refresh(db_recipe)
    return db_recipe


# READ ALL
def read_all(db: Session):
    return db.query(models.Recipe).all()


# READ ONE
def read_one(db: Session, recipe_id: int):
    obj = db.query(models.Recipe).filter(models.Recipe.id == recipe_id).first()
    if not obj:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return obj


# UPDATE (partial update supported)
def update(db: Session, recipe_id: int, recipe: schemas.RecipeUpdate):
    q = db.query(models.Recipe).filter(models.Recipe.id == recipe_id)
    if not q.first():
        raise HTTPException(status_code=404, detail="Recipe not found")
    update_data = recipe.model_dump(exclude_unset=True)
    q.update(update_data, synchronize_session=False)
    db.commit()
    return q.first()


# DELETE
def delete(db: Session, recipe_id: int):
    q = db.query(models.Recipe).filter(models.Recipe.id == recipe_id)
    if not q.first():
        raise HTTPException(status_code=404, detail="Recipe not found")
    q.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)