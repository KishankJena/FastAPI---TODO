from fastapi import Depends, APIRouter, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from backend.app.db import get_db
from sqlalchemy.orm import Session
from backend.app.users import service as user_service
from backend.app.users.schema import UserCreate


router = APIRouter(prefix="/user", tags=["users"])


@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    return user_service.register_user(db, user)


@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    access_token = user_service.login(db, form_data)
    if not access_token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"access_token": access_token, "token_type": "bearer"}