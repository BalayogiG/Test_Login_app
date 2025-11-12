from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.hash import bcrypt_sha256 as bcrypt
from db import SessionLocal
from models import User
import hashlib
from pydantic import BaseModel

router = APIRouter()

class UserCreate(BaseModel):
    username: str
    password: str


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register")
def register(data: UserCreate, db: Session = Depends(get_db)):
    # Pre-hash to handle long inputs
    sha_hash = hashlib.sha256(data.password.encode("utf-8")).hexdigest()
    hashed = bcrypt.hash(sha_hash)
    user = User(username=data.username, password_hash=hashed)
    db.add(user)
    db.commit()
    return {"message": "User registered successfully"}

@router.post("/login")
def login(data: UserCreate, db: Session = Depends(get_db)):
    sha_hash = hashlib.sha256(data.password.encode("utf-8")).hexdigest()
    user = db.query(User).filter(User.username == data.username).first()
    if not user or not bcrypt.verify(sha_hash, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": f"Welcome, {data.username}!"}
