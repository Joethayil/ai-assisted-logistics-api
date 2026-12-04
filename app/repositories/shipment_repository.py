from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Shipment

def create_shipment(db: Session, shipment: Shipment)->Shipment:
    db.add(shipment)
    db.commit()
    db.refresh(shipment)
    return shipment

def get_shipment_by_id(db: Session, shipment_id: str):
    return db.get(Shipment, shipment_id)

def get_all_shipments(db:Session):
    statement = select (Shipment).order_by(Shipment.created_at.desc())
    return db.scalars(statement).all()

def update_shipment(db: Session, shipment: Shipment) -> Shipment:
    db.commit()
    db.refresh(shipment)
    return shipment

def delete_shipment(db:Session, shipment: Shipment) ->None:
    db.delete(shipment)
    db.commit()
