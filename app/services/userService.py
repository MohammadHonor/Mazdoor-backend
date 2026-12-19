from app.db.database import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.userSchema import UserSchema
from app.repositories.userRepo import UserRepository
from app.exceptions.custome_exception import UserException
from fastapi import HTTPException ,status,Depends
from app.utils.jwt_helpers import hashed_password
from typing import Annotated
import logging

logger = logging.getLogger(__name__)

async def add_user(data:UserSchema,session: AsyncSession)->dict:
    
    repo = UserRepository(session)
    
    try:
        user = await repo.get_by_email(email=data.email)
        if user : 
            raise UserException(400,message="User already exists")
        data.password = hashed_password(data.password)
        await repo.create(data)
        return {"message":f"{data.username} created successfully", "status" : status.HTTP_201_CREATED}
    except Exception as e :
        raise UserException(400,message=str(e))

async def get_user_info(email:str, session:AsyncSession):
    try:
        repo = UserRepository(session)
        result = await repo.get_by_email(email=email)
        return result
    except Exception as e :
        raise HTTPException(status_code=401,detail=str(e))
async def get_list(name:str,session:AsyncSession): 
    try: 
        repo = UserRepository(session)
        return await repo.get_list(name)
    except Exception as e :
        raise HTTPException(status_code=402,detail=str(e))
    
class UserService:
    def __init__(self,user_repo : UserRepository)->None:
        self.user_repo = user_repo
    
    async def get_user_list(self,filters,user_role:str=None):
        try:
            return await self.user_repo.get_list(filters,user_role=user_role)
        except Exception as exc :
            raise HTTPException(status_code=500 , detail=str(exc))
    async def get_user_by_username(self,username:str):
        try:
            return await self.user_repo.get_by_username(username)
        except Exception as exc :
            raise HTTPException(status_code=500 , detail=str(exc))
        
def get_user_service(
    session:Annotated[AsyncSession,Depends(get_session)])-> UserService:
    repo = UserRepository(session=session)
    return UserService(repo)