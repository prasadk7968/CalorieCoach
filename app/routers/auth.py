from fastapi import APIRouter, Depends, HTTPException
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse
from app.services.auth import login_user, register_user

router = APIRouter()

@router.post("/login", response_model=TokenResponse)
def login(data: LoginRequest):
    return login_user(data)

@router.post("/register", response_model=TokenResponse)
def register(data: RegisterRequest):
    return register_user(data)
