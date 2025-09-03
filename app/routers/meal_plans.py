from fastapi import APIRouter, Depends
from app.schemas.meal_plans import MealPlanCreate, MealPlanResponse
from app.services.meal_plans import create_meal_plan

router = APIRouter()

@router.post("/", response_model=MealPlanResponse)
def add_meal_plan(data: MealPlanCreate):
    return create_meal_plan(data)
