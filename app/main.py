
from fastapi import FastAPI

from app.database import Base, engine
from app.routers.shipments import router as shipment_router

# Import models so SQLAlchemy knows about the tables
from app import models  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI-Assisted Logistics API",
    description="A shipment management REST API",
    version="1.0.0"
)

app.include_router(shipment_router)


@app.get("/")
def root():
    return {
        "message": "AI-Assisted Logistics API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
