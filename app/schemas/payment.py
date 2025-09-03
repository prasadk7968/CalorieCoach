from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class PaymentBase(BaseModel):
    patient_id: UUID
    amount: float
    currency: str
    status: str
    method: str
    transaction_ref: str
    organization_id: UUID

class PaymentCreate(PaymentBase):
    pass

class PaymentResponse(PaymentBase):
    id: UUID
    created_at: datetime
    class Config:
        orm_mode = True
