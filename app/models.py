from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Supplier(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None

class Product(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: Optional[str] = None
    price: float
    stock: int = 0
    supplier_id: Optional[int] = Field(default=None, foreign_key="supplier.id")

class Order(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    product_id: int = Field(foreign_key="product.id")
    quantity: int
    order_date: datetime = Field(default_factory=datetime.utcnow)
    status: str = "pending"  # pending, shipped, delivered

class Shipment(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    order_id: int = Field(foreign_key="order.id")
    shipped_date: Optional[datetime] = None
    delivered_date: Optional[datetime] = None
    carrier: Optional[str] = None
