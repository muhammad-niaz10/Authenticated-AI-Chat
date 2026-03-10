from passlib.context import CryptContext
from jose import JWTError, ExpiredSignatureError,jwt
from dotenv import load_dotenv
import os
from .database import session
from fastapi import Depends, HTTPException
from .models import User


load_dotenv()

secret_key=os.getenv('SECRET_KEY')

algorithm=os.getenv('ALGORITHM')


hashing = CryptContext(schemes=['bcrypt'],deprecated='auto')

def hashing_password(password:str):
    return hashing.hash(password)

def verify_password(plain_password,hashed_password):
    return hashing.verify(plain_password,hashed_password)

def generate_token(payload):
    return jwt.encode(payload,secret_key,algorithm=algorithm)


def verify_token(token):
    try:
        payload = jwt.decode(token, secret_key, algorithms=[algorithm])
        return payload
    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")


from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
bearer_scheme = HTTPBearer() 

def current_user(credentials:HTTPAuthorizationCredentials=Depends(bearer_scheme)):
    token = credentials.credentials
    payload = verify_token(token)

    if not payload:
        raise HTTPException(status_code=400,detail="invalid token")

    user_id = payload.get("sub")


    db=session()

    user = db.query(User).filter(User.id ==  user_id).first()

    if not user:
        raise HTTPException(status_code=400,detail="invalid user")

    return user