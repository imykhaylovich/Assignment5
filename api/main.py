from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from .models import models, schemas
from .controllers import orders
from .dependencies.database import engine, get_db
from api.models.schemas import SandwichCreate, SandwichUpdate, Sandwich,ResourceCreate, ResourceUpdate, Resource, RecipeCreate, RecipeUpdate,Recipe,OrderDetailCreate, OrderDetailUpdate, OrderDetail
import api.controllers.sandwiches as sandwiches
from api.controllers import resources
from api.controllers import recipes
from api.controllers import order_details

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/orders/", response_model=schemas.Order, tags=["Orders"])
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    return orders.create(db=db, order=order)


@app.get("/orders/", response_model=list[schemas.Order], tags=["Orders"])
def read_orders(db: Session = Depends(get_db)):
    return orders.read_all(db)


@app.get("/orders/{order_id}", response_model=schemas.Order, tags=["Orders"])
def read_one_order(order_id: int, db: Session = Depends(get_db)):
    order = orders.read_one(db, order_id=order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="User not found")
    return order


@app.put("/orders/{order_id}", response_model=schemas.Order, tags=["Orders"])
def update_one_order(order_id: int, order: schemas.OrderUpdate, db: Session = Depends(get_db)):
    order_db = orders.read_one(db, order_id=order_id)
    if order_db is None:
        raise HTTPException(status_code=404, detail="User not found")
    return orders.update(db=db, order=order, order_id=order_id)


@app.delete("/orders/{order_id}", tags=["Orders"])
def delete_one_order(order_id: int, db: Session = Depends(get_db)):
    order = orders.read_one(db, order_id=order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="User not found")
    return orders.delete(db=db, order_id=order_id)

@app.post("/sandwiches", response_model=Sandwich, status_code=201,tags=["Sandwiches"])
def create_sandwich(payload: SandwichCreate, db: Session = Depends(get_db)):
    return sandwiches.create(db, payload)

@app.get("/sandwiches", response_model=list[Sandwich],tags=["Sandwiches"])
def list_sandwiches(db: Session = Depends(get_db)):
    return sandwiches.read_all(db)

@app.get("/sandwiches/{sid}", response_model=Sandwich,tags=["Sandwiches"])
def get_sandwich(sid: int, db: Session = Depends(get_db)):
    return sandwiches.read_one(db, sid)

@app.put("/sandwiches/{sid}", response_model=Sandwich,tags=["Sandwiches"])
def update_sandwich(sid: int, payload: SandwichUpdate, db: Session = Depends(get_db)):
    return sandwiches.update(db, sid, payload)

@app.delete("/sandwiches/{sid}", status_code=204,tags=["Sandwiches"])
def delete_sandwich(sid: int, db: Session = Depends(get_db)):
    return sandwiches.delete(db, sid)



@app.post("/resources", response_model=Resource, status_code=201,tags=["Resources"])
def create_resources(payload: ResourceCreate, db: Session = Depends(get_db)):
    return resources.create(db, payload)

@app.get("/resources", response_model=list[Resource],tags=["Resources"])
def list_resources(db: Session = Depends(get_db)):
    return resources.read_all(db)

@app.get("/resources/{sid}", response_model=Resource,tags=["Resources"])
def get_resources(sid: int, db: Session = Depends(get_db)):
    return resources.read_one(db, sid)

@app.put("/resources/{sid}", response_model=Resource,tags=["Resources"])
def update_resources(sid: int, payload: ResourceUpdate, db: Session = Depends(get_db)):
    return resources.update(db, sid, payload)

@app.delete("/resources/{sid}", status_code=204,tags=["Resources"])
def delete_resources(sid: int, db: Session = Depends(get_db)):
    return resources.delete(db, sid)



@app.post("/recipes", response_model=Recipe, status_code=201, tags=["Recipes"])
def create_recipe(payload: RecipeCreate, db: Session = Depends(get_db)):
    return recipes.create(db, payload)

@app.get("/recipes", response_model=list[Recipe], tags=["Recipes"])
def list_recipes(db: Session = Depends(get_db)):
    return recipes.read_all(db)

@app.get("/recipes/{rid}", response_model=Recipe, tags=["Recipes"])
def get_recipe(rid: int, db: Session = Depends(get_db)):
    return recipes.read_one(db, rid)

@app.put("/recipes/{rid}", response_model=Recipe, tags=["Recipes"])
def update_recipe(rid: int, payload: RecipeUpdate, db: Session = Depends(get_db)):
    return recipes.update(db, rid, payload)

@app.delete("/recipes/{rid}", status_code=204, tags=["Recipes"])
def delete_recipe(rid: int, db: Session = Depends(get_db)):
    return recipes.delete(db, rid)


@app.post("/order_details", response_model=OrderDetail, status_code=201, tags=["Order Details"])
def create_order_detail(payload: OrderDetailCreate, db: Session = Depends(get_db)):
    return order_details.create(db, payload)

@app.get("/order_details", response_model=list[OrderDetail], tags=["Order Details"])
def list_order_details(db: Session = Depends(get_db)):
    return order_details.read_all(db)

@app.get("/order_details/{did}", response_model=OrderDetail, tags=["Order Details"])
def get_order_detail(did: int, db: Session = Depends(get_db)):
    return order_details.read_one(db, did)

@app.put("/order_details/{did}", response_model=OrderDetail, tags=["Order Details"])
def update_order_detail(did: int, payload: OrderDetailUpdate, db: Session = Depends(get_db)):
    return order_details.update(db, did, payload)

@app.delete("/order_details/{did}", status_code=204, tags=["Order Details"])
def delete_order_detail(did: int, db: Session = Depends(get_db)):
    return order_details.delete(db, did)
