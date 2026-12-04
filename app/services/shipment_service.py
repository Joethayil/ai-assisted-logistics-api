from datetime import datetime, timezone
from uuid import uuid4

from sqlalchemy.orm import Session

from app import models
from app.exceptions import(
    InvalidStatusTransitionError, ShipmentNotFoundError
)

from app.repositories import shipment_repository as repository
from app.schemas import ShipmentStatus, ShipmentCreate

ALLOWED_TRANSITIONS = {
    ShipmentStatus.CREATED: ShipmentStatus.PICKED_UP,
    ShipmentStatus.PICKED_UP: ShipmentStatus.IN_TRANSIT,
    ShipmentStatus.IN_TRANSIT: ShipmentStatus.DELIVERED
}

def create_shipment(db:Session, payload: ShipmentCreate):
    shipment = models.Shipment(
        id = str(uuid4()),
        orgin = payload.orgin,
        destination = payload.destination,
        status = ShipmentStatus.CREATED.value,
        estimated_delivery = payload.estimated_delivery
    )
    return repository.create_shipment(db, shipment)

def get_shipment(db: Session, shipment_id: str):
    shipment = repository.get_shipment_by_id(db, shipment_id)

    if shipment is None:
        raise ShipmentNotFoundError(shipment_id)

    return shipment

def get_shipments(db: Session):
    return repository.get_all_shipments(db)

def update_shipment_status(
    db: Session,
    shipment_id: str,
    new_status: ShipmentStatus
):
    shipment = get_shipment(db, shipment_id)

    current_status = ShipmentStatus(shipment.status)

    allowed_next_status = ALLOWED_TRANSITIONS.get(current_status)

    if allowed_next_status != new_status:
        raise InvalidStatusTransitionError(
            f"Invalid status transition: "
            f"{current_status.value} -> {new_status.value}"
        )

    shipment.status = new_status.value
    shipment.updated_at = datetime.now(timezone.utc)

    return repository.update_shipment(db, shipment)


def delete_shipment(db: Session, shipment_id: str):
    shipment = get_shipment(db, shipment_id)
    repository.delete_shipment(db, shipment)
