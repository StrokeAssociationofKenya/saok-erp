from fastapi import APIRouter
from pydantic import BaseModel
router = APIRouter()

class UserOut(BaseModel):
    id: int
    username: str
    full_name: str
    role: str

@router.get('/', response_model=list[UserOut])
async def list_users():
    # stubbed response; integrate with DB
    return [{"id":1,"username":"admin","full_name":"Admin User","role":"admin"}]
