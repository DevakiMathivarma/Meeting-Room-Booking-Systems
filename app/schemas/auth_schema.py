from pydantic import BaseModel,EmailStr,Field,field_validator
from typing import Optional
from enum import Enum


#user roles
class UserRole(str,Enum):
    ADMIN="admin"
    EMPLOYEE="employee"


#base user schema
class UserBase(BaseModel):
    name:str=Field(...,min_length=3,max_length=100)
    email:EmailStr

    @field_validator("name")
    @classmethod
    def validate_name(cls,value):
        value=value.strip()
        if not value:
            raise ValueError("name cannot be empty")
        return value


#register schema
class RegisterSchema(UserBase):
    password:str=Field(...,min_length=6,max_length=100)


#login schema
class LoginSchema(BaseModel):
    email:EmailStr
    password:str=Field(...,min_length=6,max_length=100)


#user response
class UserResponse(UserBase):
    id:int
    role:UserRole
    is_active:bool

    model_config={"from_attributes":True}


#token response
class TokenSchema(BaseModel):
    access_token:str
    token_type:str


#token payload
class TokenData(BaseModel):
    id:Optional[int]=None
    role:Optional[UserRole]=None