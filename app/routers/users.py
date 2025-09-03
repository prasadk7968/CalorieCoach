from fastapi import APIRouter, Depends
from app.schemas.users import UserCreate, UserResponse
from app.services.users import create_user

router = APIRouter()

@router.post("/", response_model=UserResponse)
def add_user(data: UserCreate):
    return create_user(data)
