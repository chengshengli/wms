from sqlalchemy.orm import Session
from . import models, schemas

# Product
def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()

def get_product_by_sku(db: Session, sku: str):
    return db.query(models.Product).filter(models.Product.sku == sku).first()

def get_products(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Product).offset(skip).limit(limit).all()

def create_product(db: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# Inventory
def get_inventory_by_product(db: Session, product_id: int):
    return db.query(models.Inventory).filter(models.Inventory.product_id == product_id).all()

def add_inventory(db: Session, inventory: schemas.InventoryCreate):
    # Check if inventory exists for this product at this location
    db_inv = db.query(models.Inventory).filter(
        models.Inventory.product_id == inventory.product_id,
        models.Inventory.location == inventory.location
    ).first()

    if db_inv:
        db_inv.quantity += inventory.quantity
    else:
        db_inv = models.Inventory(**inventory.dict())
        db.add(db_inv)

    db.commit()
    db.refresh(db_inv)
    return db_inv

# Inbound
def create_inbound_order(db: Session, order: schemas.InboundOrderCreate):
    db_order = models.InboundOrder(reference_id=order.reference_id)
    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    for item in order.items:
        db_item = models.InboundOrderItem(
            inbound_order_id=db_order.id,
            product_id=item.product_id,
            quantity_expected=item.quantity_expected
        )
        db.add(db_item)

    db.commit()
    db.refresh(db_order)
    return db_order

def get_inbound_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.InboundOrder).offset(skip).limit(limit).all()

# Outbound
def create_outbound_order(db: Session, order: schemas.OutboundOrderCreate):
    db_order = models.OutboundOrder(
        order_id=order.order_id,
        customer_name=order.customer_name,
        address=order.address
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)

    for item in order.items:
        db_item = models.OutboundOrderItem(
            outbound_order_id=db_order.id,
            product_id=item.product_id,
            quantity=item.quantity
        )
        db.add(db_item)

    db.commit()
    db.refresh(db_order)
    return db_order

def get_outbound_orders(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.OutboundOrder).offset(skip).limit(limit).all()
