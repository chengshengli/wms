from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from enum import Enum

class InboundStatus(str, Enum):
    PENDING = "PENDING"
    RECEIVED = "RECEIVED"
    CANCELLED = "CANCELLED"

class OutboundStatus(str, Enum):
    PENDING = "PENDING"
    SHIPPED = "SHIPPED"
    CANCELLED = "CANCELLED"

# Product Schemas
class ProductBase(BaseModel):
    sku: str
    name: str
    description: Optional[str] = None
    weight: Optional[float] = None
    dimensions: Optional[str] = None

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int
    class Config:
        orm_mode = True

# Inventory Schemas
class InventoryBase(BaseModel):
    location: str
    quantity: int

class InventoryCreate(InventoryBase):
    product_id: int

class Inventory(InventoryBase):
    id: int
    product_id: int
    class Config:
        orm_mode = True

# Inbound Schemas
class InboundOrderItemBase(BaseModel):
    product_id: int
    quantity_expected: int

class InboundOrderItemCreate(InboundOrderItemBase):
    pass

class InboundOrderItem(InboundOrderItemBase):
    id: int
    quantity_received: int
    class Config:
        orm_mode = True

class InboundOrderBase(BaseModel):
    reference_id: str

class InboundOrderCreate(InboundOrderBase):
    items: List[InboundOrderItemCreate]

class InboundOrder(InboundOrderBase):
    id: int
    status: InboundStatus
    created_at: datetime
    items: List[InboundOrderItem]
    class Config:
        orm_mode = True

# Outbound Schemas
class OutboundOrderItemBase(BaseModel):
    product_id: int
    quantity: int

class OutboundOrderItemCreate(OutboundOrderItemBase):
    pass

class OutboundOrderItem(OutboundOrderItemBase):
    id: int
    class Config:
        orm_mode = True

class OutboundOrderBase(BaseModel):
    order_id: str
    customer_name: str
    address: str

class OutboundOrderCreate(OutboundOrderBase):
    items: List[OutboundOrderItemCreate]

class OutboundOrder(OutboundOrderBase):
    id: int
    status: OutboundStatus
    created_at: datetime
    items: List[OutboundOrderItem]
    class Config:
        orm_mode = True
