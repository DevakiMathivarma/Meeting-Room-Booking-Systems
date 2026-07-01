from fastapi import HTTPException,status
from sqlalchemy.orm import Session

from app.models import User,UserRole
from app.schemas.auth_schema import RegisterSchema,LoginSchema
from app.utils.auth import hash_password,verify_password,create_access_token


#register user
def register_service(user:RegisterSchema,db:Session):

    #check email already exists
    existing_user=db.query(User).filter(User.email==user.email).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="email already registered"
        )

    #create new user
    new_user=User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        role=UserRole.EMPLOYEE
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


#login user
def login_service(user:LoginSchema,db:Session):

    #check user exists
    existing_user=db.query(User).filter(User.email==user.email).first()

    if existing_user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid email or password"
        )

    #check account active
    if not existing_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="user account is inactive"
        )

    #verify password
    if not verify_password(user.password,existing_user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid email or password"
        )

    #generate jwt token
    access_token=create_access_token(
        {
            "id":existing_user.id,
            "role":existing_user.role.value
        }
    )

    return {
        "access_token":access_token,
        "token_type":"bearer"
    }