from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from .database import get_session
from . import crud, models, schemas

router = APIRouter()

# Supplier
@router.post("/suppliers")
def add_supplier(payload: schemas.SupplierCreate, session: Session = Depends(get_session)):
    supplier = models.Supplier.from_orm(payload)
    return crud.create_supplier(session, supplier)

@router.get("/suppliers")
def get_suppliers(session: Session = Depends(get_session)):
    return crud.list_suppliers(session)

# Product
@router.post("/products")
def add_product(payload: schemas.ProductCreate, session: Session = Depends(get_session)):
    product = models.Product.from_orm(payload)
    return crud.create_product(session, product)

@router.get("/products")
def get_products(session: Session = Depends(get_session)):
    return crud.list_products(session)

@router.patch("/products/{product_id}/stock")
def change_stock(product_id: int, quantity: int, session: Session = Depends(get_session)):
    updated = crud.update_stock(session, product_id, quantity)
    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated

# Orders
@router.post("/orders")
def add_order(payload: schemas.OrderCreate, session: Session = Depends(get_session)):
    order = models.Order.from_orm(payload)
    return crud.create_order(session, order)

@router.get("/orders")
def get_orders(session: Session = Depends(get_session)):
    return crud.list_orders(session)

@router.patch("/orders/{order_id}/status")
def change_order_status(order_id: int, status: str, session: Session = Depends(get_session)):
    updated = crud.update_order_status(session, order_id, status)
    if not updated:
        raise HTTPException(status_code=404, detail="Order not found")
    return updated

# Shipment
@router.post("/shipments")
def add_shipment(payload: schemas.ShipmentCreate, session: Session = Depends(get_session)):
    shipment = models.Shipment.from_orm(payload)
    return crud.create_shipment(session, shipment)

@router.get("/shipments")
def get_shipments(session: Session = Depends(get_session)):
    return crud.list_shipments(session)

@router.patch("/shipments/{shipment_id}")
def update_shipment(shipment_id: int, shipped_date=None, delivered_date=None, session: Session = Depends(get_session)):
    updated = crud.update_shipment_dates(session, shipment_id, shipped_date, delivered_date)
    if not updated:
        raise HTTPException(status_code=404, detail="Shipment not found")
    return updated
