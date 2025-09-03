from fastapi import APIRouter, Depends
from app.schemas.transactions import TransactionCreate, TransactionResponse
from app.services.transactions import create_transaction

router = APIRouter()

@router.post("/", response_model=TransactionResponse)
def add_transaction(data: TransactionCreate):
    return create_transaction(data)
