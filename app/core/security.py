from datetime import datetime,timedelta,timezone
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
import jwt
from app.core.config import settings
from typing import Annotated
from pwdlib import PasswordHash
from app.core.endpoints import USER_BASE

oauth2_scheme=OAuth2PasswordBearer(tokenUrl=f"{USER_BASE}/login")


password_hash = PasswordHash.recommended()

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def hashed_password(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)


def get_password_hash(password):
    return password_hash.hash(password)

def get_user(db, username: str):
    if username in db:
        user_dict = db[username]
        return UserInDB(**user_dict)
    
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
        print("expire_delta",expire)
    else:
        expire = datetime.now(timezone.utc) + timedelta(settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        print("expire",expire)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt

def get_payload(token: Annotated[str, Depends(oauth2_scheme)]):
    print("get_payload called with token:", token)
    return jwt.decode(jwt=token,key=settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])




    
    

