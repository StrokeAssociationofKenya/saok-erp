from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext

router = APIRouter()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET_KEY = "replace-with-secret"  # override via env in production
ALGORITHM = "HS256"

class LoginIn(BaseModel):
    username: str
    password: str

@router.post('/login')
async def login(payload: LoginIn):
    # NOTE: replace with DB lookup
    if payload.username == "admin" and payload.password == "admin":
        to_encode = {"sub": payload.username, "exp": datetime.utcnow() + timedelta(hours=2)}
        token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return {"access_token": token, "token_type": "bearer"}
    raise HTTPException(status_code=401, detail="Invalid credentials")
