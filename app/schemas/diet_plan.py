from pydantic import BaseModel
from uuid import UUID
from datetime import date, datetime

class DietPlanBase(BaseModel):
    patient_id: UUID
    dietician_id: UUID
    title: str
    notes: str
    starts_on: date
    ends_on: date
    status: str
    organization_id: UUID

class DietPlanCreate(DietPlanBase):
    pass

class DietPlanResponse(DietPlanBase):
    id: UUID
    created_at: datetime
    class Config:
        orm_mode = True
