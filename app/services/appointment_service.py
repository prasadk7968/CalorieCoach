from app.models.appointment import Appointment
from app.database import SessionLocal
from sqlalchemy.orm import Session
from uuid import UUID

def create_appointment(db: Session, appointment_data):
    appointment = Appointment(**appointment_data.dict())
    db.add(appointment)
    db.commit()
    db.refresh(appointment)
    return appointment

def get_appointments_by_org(db: Session, organization_id: UUID):
    return db.query(Appointment).filter(Appointment.organization_id == organization_id).all()
