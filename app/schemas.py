from datetime import date, datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, field_validator, model_validator

class ShipmentStatus(str, Enum):
    CREATED = "Created"
    PICKED_UP = "Picked up"
    IN_TRANSIT = "In Transit"
    DELIVERED = "Delivered"

class ShipmentCreate(BaseModel):
    orgin: str
    destination: str
    estimated_delivery: str

    @field_validator("orgin", "destination")
    @classmethod
    def validate_location(cls, value: str)-> str:
        value = value.strip()

        if not value:
            raise ValueError

        return value
    @model_validator(mode='after')
    def validate_route(self):
        if self.orgin.casefold() == self.destination.casefold():
            raise ValueError("Orgin and Destination must differ")
        if self.estimated_delivery < date.today():
            raise ValueError("Estimated delivery cannot be in the past")
        return self

class ShipmentStatusUpdate(BaseModel):
    status: ShipmentStatus

class ShipmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str
    origin: str
    destination: str
    status: ShipmentStatus
    estimated_delivery: date
    created_at: datetime
    updated_at: datetime