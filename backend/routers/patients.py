from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional
router = APIRouter()

class PatientCreate(BaseModel):
    first_name: str
    last_name: str
    dob: Optional[str]
    county: Optional[str]
    diagnosis: Optional[str]

class PatientOut(PatientCreate):
    id: int

_db = []
_id = 1

@router.post('/', response_model=PatientOut)
async def create_patient(p: PatientCreate):
    global _id
    item = p.dict()
    item['id'] = _id
    _id += 1
    _db.append(item)
    return item

@router.get('/', response_model=list[PatientOut])
async def list_patients():
    return _db

@router.get('/{patient_id}', response_model=PatientOut)
async def get_patient(patient_id: int):
    for it in _db:
        if it['id'] == patient_id:
            return it
    raise HTTPException(status_code=404, detail="Not found")
