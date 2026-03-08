from fastapi import APIRouter
from .service import categorize

router = APIRouter(prefix="/transactions", tags=["transactions"])

@router.post("/categorize")
def categorize_transactions(transactions: list):
    return categorize(transactions)