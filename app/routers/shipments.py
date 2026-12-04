from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.exceptions import (
    InvalidStatusTransitionError,
    ShipmentNotFoundError,
)
from app.schemas import (
    ShipmentCreate,
    ShipmentResponse,
    ShipmentStatusUpdate,
)
from app.services import shipment_service

router = APIRouter(prefix="/shipments", tags= ["Shipments"])

@router.post(
    "",
    response_model=ShipmentResponse,
    status_code=status.HTTP_201_CREATED
)

def create_shipment(
    payload: ShipmentCreate,
    db: Session = Depends(get_db)
):
    return shipment_service.create_shipment(db, payload)

@router.get("", response_model=list[ShipmentResponse])
def list_shipments(db: Session = Depends(get_db)):
    return shipment_service.get_shipments(db)


@router.get("/{shipment_id}", response_model=ShipmentResponse)
def get_shipment(
    shipment_id: str,
    db: Session = Depends(get_db)
):
    try:
        return shipment_service.get_shipment(db, shipment_id)
    except ShipmentNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )


@router.patch(
    "/{shipment_id}/status",
    response_model=ShipmentResponse
)
def update_status(
    shipment_id: str,
    payload: ShipmentStatusUpdate,
    db: Session = Depends(get_db)
):
    try:
        return shipment_service.update_shipment_status(
            db, shipment_id, payload.status
        )

    except ShipmentNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )

    except InvalidStatusTransitionError as exc:
        raise HTTPException(
            status_code=409,
            detail=str(exc)
        )


@router.delete(
    "/{shipment_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_shipment(
    shipment_id: str,
    db: Session = Depends(get_db)
):
    try:
        shipment_service.delete_shipment(db, shipment_id)

    except ShipmentNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Shipment not found"
        )