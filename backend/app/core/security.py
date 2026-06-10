from datetime import datetime, timedelta
from backend.app.core.config import settings

from jose import jwt
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated= "auto")

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

def create_access_token(data: dict):
    payload = data.copy()
    expire = (datetime.utcnow() + timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES))

    payload["exp"] = expire
    
    return jwt.encode(payload, SECRET_KEY, algorithm = ALGORITHM)