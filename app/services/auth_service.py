from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_session
from typing import Annotated
from app.repositories.userRepo import UserRepository
from app.core.security import verify_password
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_session
from datetime import timedelta
from app.core.security import create_access_token
from app.core.config import settings
from fastapi import HTTPException,status
from fastapi import Depends
class AuthService:
    def __init__(self, user_repository):
        self.user_repository = user_repository
        
    async def authenticate_user(self,email: str, password: str):
        user = await self.user_repository.get_by_email (email=email)
        if not user:
            return False
        if not verify_password(password, user.password):
            return False
        return user
    async def user_login(self,email:str,password: str):
        
        user = await self.authenticate_user(email=email, password=password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.username}, expires_delta=access_token_expires
        )    
        # response.set_cookie(
        #     key="access_token",
        #     value=access_token,
        #     httponly=True,   
        #     secure=True,     
        #     samesite="strict",
        #     max_age=int(access_token_expires.total_seconds()) 
        # )
        return {"name": user.username, "email": user.email, "access_token": access_token, "token_type": "bearer"}
    
def get_auth_service(
    session:Annotated[AsyncSession,Depends(get_session)])-> AuthService:
    user_repository = UserRepository(session=session)
    return AuthService(user_repository)