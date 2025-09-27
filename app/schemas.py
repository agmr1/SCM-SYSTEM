from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class SupplierCreate(BaseModel):
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None

class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int
    supplier_id: Optional[int] = None

class OrderCreate(BaseModel):
    product_id: int
    quantity: int
    status: Optional[str] = "pending"

class ShipmentCreate(BaseModel):
    order_id: int
    carrier: Optional[str] = None
