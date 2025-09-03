from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class AppointmentBase(BaseModel):
    patient_id: UUID
    dietician_id: UUID
    starts_at: datetime
    ends_at: datetime
    status: str
    reason: str
    organization_id: UUID

class AppointmentCreate(AppointmentBase):
    pass

class AppointmentResponse(AppointmentBase):
    id: UUID
    created_at: datetime
    class Config:
        orm_mode = True
