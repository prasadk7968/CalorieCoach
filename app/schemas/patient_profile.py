from pydantic import BaseModel
from uuid import UUID
from datetime import date, datetime

class PatientProfileBase(BaseModel):
    user_id: UUID
    dob: date
    sex: str
    height_cm: float
    weight_kg: float
    allergies: str
    conditions: str
    medications: str
    notes: str
    organization_id: UUID

class PatientProfileCreate(PatientProfileBase):
    pass

class PatientProfileResponse(PatientProfileBase):
    id: UUID
    created_at: datetime
    updated_at: datetime
    class Config:
        orm_mode = True
