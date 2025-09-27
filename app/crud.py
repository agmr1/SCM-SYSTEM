from sqlmodel import Session, select
from . import models

# Supplier
def create_supplier(session: Session, supplier: models.Supplier):
    session.add(supplier)
    session.commit()
    session.refresh(supplier)
    return supplier

def list_suppliers(session: Session):
    return session.exec(select(models.Supplier)).all()

# Product
def create_product(session: Session, product: models.Product):
    session.add(product)
    session.commit()
    session.refresh(product)
    return product

def list_products(session: Session):
    return session.exec(select(models.Product)).all()

def update_stock(session: Session, product_id: int, quantity: int):
    product = session.get(models.Product, product_id)
    if product:
        product.stock = quantity
        session.add(product)
        session.commit()
        session.refresh(product)
    return product

# Order
def create_order(session: Session, order: models.Order):
    session.add(order)
    session.commit()
    session.refresh(order)
    return order

def list_orders(session: Session):
    return session.exec(select(models.Order)).all()

def update_order_status(session: Session, order_id: int, status: str):
    order = session.get(models.Order, order_id)
    if order:
        order.status = status
        session.add(order)
        session.commit()
        session.refresh(order)
    return order

# Shipment
def create_shipment(session: Session, shipment: models.Shipment):
    session.add(shipment)
    session.commit()
    session.refresh(shipment)
    return shipment

def list_shipments(session: Session):
    return session.exec(select(models.Shipment)).all()

def update_shipment_dates(session: Session, shipment_id: int, shipped_date=None, delivered_date=None):
    shipment = session.get(models.Shipment, shipment_id)
    if shipment:
        if shipped_date:
            shipment.shipped_date = shipped_date
        if delivered_date:
            shipment.delivered_date = delivered_date
        session.add(shipment)
        session.commit()
        session.refresh(shipment)
    return shipment
