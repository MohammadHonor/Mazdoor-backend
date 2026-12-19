from datetime import datetime
from pydantic import EmailStr,BaseModel,field_validator,model_validator, computed_field, Field
from typing import Optional
from app.models.userModel import Profession , UserRole
from typing import List
class UserSchema(BaseModel):
    username: str
    gender: str
    phone_number: str
    password: str
    email: str
    role: Optional[UserRole] = UserRole.EMPLOYEE
    
    # These must be explicitly defined here so FastAPI accepts them from JSON:
    profession: Optional[Profession] = Profession.LABOUR
    sub_profession: Optional[List[str]] = []
    rating: Optional[float] = 0.0
    salary: Optional[float] = 0.0
    is_active: Optional[bool] = False
    is_verified: Optional[bool] = False

    # @field_validator('username')
    # def validate_username(cls,value:str)->str:

    #     if len(value) <= 3 :
    #         raise ValueError("username must contains more than 3 character")
    #     elif len(value ) >= 20 :
    #         raise ValueError("username must contains less than 20 character")
    #     return value
    
    # @field_validator('password')
    # def strong_password(cls,value:str)->str:

        # if not any( c.isupper() for c in value):
        #     raise ValueError('Password must include at least one uppercase letter')
        
        # if not any(c.islower() for c in value):
        #     raise ValueError("Password must include at least one lowercase letter")
        
        # if not any(c.isdigit() for c in value):
        #     raise ValueError("Password must include at least one digit")
        
        # if not any(c in "!@#$%^&*()-_=+[{]}\|;:',<.>/?`~" for c in value):
        #     raise ValueError("Password must include at least one special character")
        
        # return value
    # @model_validator

    

# class ReadUser(BaseModel):
#     first_name:str
#     last_name:str

# class UserInDB(UserCreate):
#     hashed_password = str

class LoginRequest(BaseModel):
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    gender : str
    phone_number: str
    role: str
    profession:str
    sub_profession: List[str]
    rating: float
    salary :float
    is_active: bool
    is_verified: bool


class UserFilterParams(BaseModel):
    # Field allows you to add rules like min_length, max_length, descriptions
    role: Optional[str] = Field(default=None, description="Filter by user role")
    name: Optional[str] = Field(default=None, min_length=1, description="Filter by name")
    skills: Optional[str] = Field(default=None, description="Filter by skill/profession")
    is_active: Optional[bool] = Field(default=None, description="Filter by active status")
    page:int = Field(default=1, description="Page number for pagination")
    size:int = Field(default=10, le=50, description="Number of items per page for pagination")
    
class UserInDB(UserSchema):
    hashed_password: str