from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter()

class Program(BaseModel):
    id: int
    name: str
    pillar: str
    counties: list[str] = []

_programs = [
    {"id":1,"name":"Awareness Campaign","pillar":"Awareness & Prevention","counties":["Nairobi","Mombasa"]}
]

@router.get('/', response_model=list[Program])
async def list_programs():
    return _programs
