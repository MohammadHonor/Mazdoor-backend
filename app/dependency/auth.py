from fastapi import Depends
from typing import Annotated
from app.exceptions.credential_exception import credentials_exception
from app.core.config import settings
from app.core.security import get_payload
from jwt.exceptions import InvalidTokenError
from app.schemas.auth import TokenData
from fastapi import HTTPException
from app.schemas.userSchema import UserSchema
from app.core.security import oauth2_scheme
from app.utils.jwt_helpers import verify_password,hashed_password
from app.services.userService import get_user_info
from app.db.database import get_session
from app.services.userService import UserService
from app.services.userService import get_user_service



async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)],
     user_service: Annotated[UserService,Depends(get_user_service)]):
    print("token",token)
    try:
        payload =get_payload(token)
        print("payload",payload)
        username = payload.get("sub")
        if username is None:
            raise credentials_exception
        token_data = TokenData(username=username)
        print("token_data",token_data)
    except InvalidTokenError:
        raise credentials_exception
    user = await user_service.get_user_by_username(username=token_data.username)
    if user is None:
        raise credentials_exception
    return user

async def get_current_active_user(
    current_user: Annotated[UserSchema, Depends(get_current_user)],
):
    if current_user.disabled:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user


