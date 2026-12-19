from fastapi import APIRouter,Depends,HTTPException,status,Query, Header,Cookie, Response,Request
from fastapi.responses import JSONResponse
from typing import List,Annotated
from app.core import USER_BASE
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.database import get_session
from app.schemas.userSchema import UserSchema
from app.services.userService import add_user
from app.schemas.userSchema import UserResponse
from app.schemas.userSchema import UserFilterParams
from app.services.userService import UserService
from app.services.userService import get_user_service
from app.dependency.auth import get_current_user

router = APIRouter(prefix=USER_BASE,tags=["User"])

@router.get("/",
    
    summary="Get user by ID",
    description="""
    This endpoint returns a user by their ID.
    
    - Make sure the ID exists.
    - Returns `404` if user is not found.

    **Usage**:
    ```bash
    curl -X GET /api/v1/users/123
    ```
    """,
    tags=["User"])
# async def get_user(limit: Optional[int] = Query(default=None, ge=0),
#     skip: Optional[int] = Query(default=None, ge=0)):
#     if limit and skip :
#         print(limit,skip)
#     return Response(content="get user",status_code=200)

async def get_user(limit: Annotated[int,Query()]=None,
    skip: Annotated[int,Query(ge=0)]=None):
    if limit and skip :
        print(limit,skip)
    return Response(content="get user",status_code=200)

@router.get("/secure")
async def auth(authorize:str=Header(default=None)):
    return authorize

@router.get("/read-cookies")
async def read(session_id:str=Cookie(default=None),request:Request=None):
    print(request.cookies)
    return session_id

@router.post("/register")
async def register(user_data:UserSchema, session : Annotated[AsyncSession, Depends(get_session)]) :
    # background_tasks.add_task(send_welcome_email,user_data.email)
    print("register route called")
    return await add_user(user_data,session)

@router.patch("/update")
async def update_user()->dict:
    pass

@router.delete("/{id}")
async def remove_user(id:int)->dict:
    return {id:"this id is deleted now"}



@router.get("/list", response_model= List[UserResponse])
async def list(
    current_user: Annotated[UserSchema, Depends(get_current_user)],
    user_service: Annotated[UserService, Depends(get_user_service)],
    filters:Annotated[UserFilterParams,Depends()]):
    user_role = current_user.role.value
    return await user_service.get_user_list(filters,user_role=user_role)

    