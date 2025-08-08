from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter()

class Donation(BaseModel):
    id: int
    donor: str
    amount: float
    currency: str = "USD"
    received_at: str

_donations = []
_next = 1

@router.post('/donations', response_model=Donation)
async def create_donation(d: Donation):
    global _next
    d.id = _next; _next += 1
    _donations.append(d.dict())
    return d

@router.get('/donations', response_model=list[Donation])
async def list_donations():
    return _donations
