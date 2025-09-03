from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.appointment import AppointmentCreate, AppointmentResponse
from app.services.appointment_service import create_appointment, get_appointments_by_org
from app.database import SessionLocal
from uuid import UUID

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=AppointmentResponse)
def add_appointment(data: AppointmentCreate, db: Session = Depends(get_db)):
    return create_appointment(db, data)

@router.get("/org/{organization_id}", response_model=list[AppointmentResponse])
def list_appointments(organization_id: UUID, db: Session = Depends(get_db)):
    return get_appointments_by_org(db, organization_id)
