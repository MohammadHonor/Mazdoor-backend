from fastapi import APIRouter,Depends, Response
from typing import Annotated
from app.core import USER_BASE

from app.schemas.userSchema import LoginRequest
from app.services.auth_service import AuthService,get_auth_service
from fastapi.security import OAuth2PasswordRequestForm
from app.dependency.auth import get_current_user


router = APIRouter(prefix=USER_BASE,tags=["User"])

@router.post("/login")
async def login_user(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    auth_service:Annotated[AuthService,Depends(get_auth_service)]
    ):
    print(form_data)
    email = form_data.username.strip().lower()
    # print("login_user called with email:", email)
    return await auth_service.user_login(email=email,password=form_data.password)
