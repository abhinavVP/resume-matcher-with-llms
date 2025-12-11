from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from backend.db import models
from backend.db.database import get_db
from backend.services.auth import verify_password, hash_password

router = APIRouter()

@router.post('/register')
def register(
    username: str = Body(...),
    password: str = Body(...),
    db: Session = Depends(get_db)
) -> dict:

    if db.query(models.User).filter(models.User.username == username).first():
        raise HTTPException(status_code=400, detail="Username already exists")
    
    hashed_password = hash_password(password)
    
    user = models.User(
        username=username,
        password=hashed_password
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return {
        "message": "User registered successfully",
        "user_id": user.user_id
    }

@router.post('/login')
def login(
    username: str = Body(...),
    password: str = Body(...),
    db: Session = Depends(get_db)
) -> dict:
    user = db.query(models.User).filter(models.User.username == username).first()
    if not user or not verify_password(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")

    return {"message": "Login successful", "user_id": user.user_id}