from datetime import datetime,timedelta,timezone
from dotenv import load_dotenv
from jose import JWTError,jwt
from passlib.context import CryptContext
import os


#load environment variables
load_dotenv()


#password hashing context
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")


#jwt settings
SECRET_KEY=os.getenv("SECRET_KEY")
ALGORITHM=os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES",30))


#hash password
def hash_password(password:str):
    return pwd_context.hash(password)


#verify password
def verify_password(plain_password:str,hashed_password:str):
    return pwd_context.verify(plain_password,hashed_password)


#create jwt access token
def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt


#decode jwt token
def decode_access_token(token:str):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except JWTError:
        return None