from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class MealBase(BaseModel):
    diet_plan_id: UUID
    meal_type: str
    description: str
    organization_id: UUID

class MealCreate(MealBase):
    pass

class MealResponse(MealBase):
    id: UUID
    created_at: datetime
    class Config:
        orm_mode = True
