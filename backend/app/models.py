import enum
from sqlalchemy import Column, Integer, String, Float, ForeignKey, Enum, DateTime
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

class InboundStatus(str, enum.Enum):
    PENDING = "PENDING"
    RECEIVED = "RECEIVED"
    CANCELLED = "CANCELLED"

class OutboundStatus(str, enum.Enum):
    PENDING = "PENDING"
    SHIPPED = "SHIPPED"
    CANCELLED = "CANCELLED"

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String, unique=True, index=True)
    name = Column(String)
    description = Column(String, nullable=True)
    weight = Column(Float, nullable=True)
    dimensions = Column(String, nullable=True)

    inventory = relationship("Inventory", back_populates="product")
    inbound_items = relationship("InboundOrderItem", back_populates="product")
    outbound_items = relationship("OutboundOrderItem", back_populates="product")

class Inventory(Base):
    __tablename__ = "inventory"

    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    location = Column(String)
    quantity = Column(Integer, default=0)

    product = relationship("Product", back_populates="inventory")

class InboundOrder(Base):
    __tablename__ = "inbound_orders"

    id = Column(Integer, primary_key=True, index=True)
    reference_id = Column(String, unique=True, index=True)
    status = Column(Enum(InboundStatus), default=InboundStatus.PENDING)
    created_at = Column(DateTime, default=datetime.utcnow)

    items = relationship("InboundOrderItem", back_populates="order")

class InboundOrderItem(Base):
    __tablename__ = "inbound_order_items"

    id = Column(Integer, primary_key=True, index=True)
    inbound_order_id = Column(Integer, ForeignKey("inbound_orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity_expected = Column(Integer)
    quantity_received = Column(Integer, default=0)

    order = relationship("InboundOrder", back_populates="items")
    product = relationship("Product", back_populates="inbound_items")

class OutboundOrder(Base):
    __tablename__ = "outbound_orders"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(String, unique=True, index=True)
    customer_name = Column(String)
    address = Column(String)
    status = Column(Enum(OutboundStatus), default=OutboundStatus.PENDING)
    created_at = Column(DateTime, default=datetime.utcnow)

    items = relationship("OutboundOrderItem", back_populates="order")

class OutboundOrderItem(Base):
    __tablename__ = "outbound_order_items"

    id = Column(Integer, primary_key=True, index=True)
    outbound_order_id = Column(Integer, ForeignKey("outbound_orders.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer)

    order = relationship("OutboundOrder", back_populates="items")
    product = relationship("Product", back_populates="outbound_items")
