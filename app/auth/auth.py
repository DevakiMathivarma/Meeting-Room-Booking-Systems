from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import User,UserRole
from app.utils.auth import decode_access_token


#oauth2 bearer token
oauth2_scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")


#get current logged in user
def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    payload=decode_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid or expired token"
        )

    user_id=payload.get("id")

    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid token"
        )

    user=db.query(User).filter(User.id==user_id).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="user not found"
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="user is inactive"
        )

    return user


#admin authorization
def admin_required(current_user:User=Depends(get_current_user)):
    if current_user.role!=UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="admin access required"
        )

    return current_user


#employee authorization
def employee_required(current_user:User=Depends(get_current_user)):
    if current_user.role!=UserRole.EMPLOYEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="employee access required"
        )

    return current_user