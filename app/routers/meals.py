from fastapi import APIRouter, Depends
from app.schemas.meals import MealCreate, MealResponse
from app.services.meals import create_meal

router = APIRouter()

@router.post("/", response_model=MealResponse)
def add_meal(data: MealCreate):
    return create_meal(data)
