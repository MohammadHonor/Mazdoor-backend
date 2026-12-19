from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.userSchema import UserSchema
from app.models.userModel import User
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from app.exceptions.repository_exception import RepositoryError
from app.exceptions.repository_exception import RecordNotFoundError
class UserRepository:
    def __init__(self,session:AsyncSession):
        self.session = session

    async def create(self,data:UserSchema):
        new_user = User(
            username=data.username,
            gender=data.gender,
            email=data.email,
            phone_number=data.phone_number,
            password=data.password,
            profession=data.profession,
            sub_profession=data.sub_profession,
            role=data.role,
            rating=data.rating,
            salary=data.salary,
            is_active=data.is_active,
            is_verified=data.is_verified    
        )
        print('create function called')
        self.session.add(new_user)
        await self.session.commit()
        await self.session.refresh(new_user)
        return data 
    
    def display(self):
        print("display function")

    async def get_by_email(self,email:str):
        result= await self.session.execute(select(User).where(User.email == email))
        user = result.scalars().first()
        if user :
            return user
        
    async def get_list(self,filters,user_role:str=None):
        try: 
            size = filters.size
            page = filters.page
            offset_value = (page - 1 ) * size
            statement = select(User).order_by(User.id).limit(size).offset(offset_value)
            
            if  user_role is not None :
                if user_role == "ADMIN":
                    statement = statement.where(User.role != "ADMIN") 
                elif user_role == "EMPLOYER":
                    statement = statement.where(User.role == "EMPLOYEE")  
                else:
                    statement = statement.where(User.role == "EMPLOYER")  
            
            if filters.name is not None :
                statement = statement.where(User.username.ilike(f"%{filters.name.strip()}%"))
            
            
            if filters.skills is not None and filters.skills.strip().lower() != 'all skill': 

                statement = statement.where(User.profession == filters.skills)
                
            if filters.is_active is not None and filters.is_active not in ['true','false'] : 
                print("is_active filter applied")
                statement = statement.where(User.is_active == filters.is_active)

            result = await self.session.execute(statement)
            user = result.scalars().all()   
        except SQLAlchemyError as exc : 
            raise RepositoryError("Database querry failed while fetching user list") from exc
        if user is None : 
            raise RecordNotFoundError("user list not found")
        return user
    async def get_by_username(self,username:str):
        try:
            result = await self.session.execute(select(User).where(User.username == username))
            user = result.scalars().first()
        except SQLAlchemyError as exc :
            raise RepositoryError("Database querry failed while fetching user by username") from exc
        if user is None :
            raise RecordNotFoundError(f"user with username {username} not found")
        return user
             

