from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from fastapi.middleware.cors import CORSMiddleware

from . import crud, models, schemas
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Amazon Overseas WMS")

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Amazon Overseas WMS API"}

# Products
@app.post("/products/", response_model=schemas.Product)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    db_product = crud.get_product_by_sku(db, sku=product.sku)
    if db_product:
        raise HTTPException(status_code=400, detail="Product with this SKU already exists")
    return crud.create_product(db=db, product=product)

@app.get("/products/", response_model=List[schemas.Product])
def read_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    products = crud.get_products(db, skip=skip, limit=limit)
    return products

# Inventory
@app.post("/inventory/", response_model=schemas.Inventory)
def add_inventory(inventory: schemas.InventoryCreate, db: Session = Depends(get_db)):
    return crud.add_inventory(db=db, inventory=inventory)

@app.get("/products/{product_id}/inventory", response_model=List[schemas.Inventory])
def read_inventory(product_id: int, db: Session = Depends(get_db)):
    return crud.get_inventory_by_product(db, product_id=product_id)

# Inbound
@app.post("/inbound/", response_model=schemas.InboundOrder)
def create_inbound(order: schemas.InboundOrderCreate, db: Session = Depends(get_db)):
    return crud.create_inbound_order(db=db, order=order)

@app.get("/inbound/", response_model=List[schemas.InboundOrder])
def read_inbound_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_inbound_orders(db, skip=skip, limit=limit)

# Outbound
@app.post("/outbound/", response_model=schemas.OutboundOrder)
def create_outbound(order: schemas.OutboundOrderCreate, db: Session = Depends(get_db)):
    return crud.create_outbound_order(db=db, order=order)

@app.get("/outbound/", response_model=List[schemas.OutboundOrder])
def read_outbound_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_outbound_orders(db, skip=skip, limit=limit)
