from fastapi import APIRouter,HTTPException,Depends
from app.schemas import User_Signup,User_Login
from app.database import session
from sqlalchemy.orm import Session
from app.models import User
from app.auth import hashing_password,verify_password,generate_token,current_user
from datetime import datetime, timedelta



router_signup = APIRouter()

def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()


@router_signup.post("/signup")
def signup_user(data:User_Signup,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.email == data.email).first()

    if user:
        raise HTTPException(status_code=400,detail="user already exsist")

    hash_pass = hashing_password(data.password)

    new_user = User(
    name=data.name,
    email=data.email,
    hashed_password=hash_pass
)

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


@router_signup.post("/login")
def login(data:User_Login,db:Session=Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()

    if not user:
        raise HTTPException(status_code=400,detail="invalid email")

    if not verify_password(data.password,user.hashed_password):
        raise HTTPException(status_code=400,detail="invalid password")

    login_user={
        "sub":str(user.id),
        "exp": datetime.utcnow() + timedelta(minutes=15)

    }

    token = generate_token(login_user)

    return {
        "token":token,
        "token_type":"bearer"
    }
