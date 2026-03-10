from pydantic import BaseModel, Field,EmailStr
from uuid import UUID



class ChatRequest(BaseModel):
    prompt : str = Field(min_length=1,max_length=300)

class Response(BaseModel):
    reply : str


class User_Signup(BaseModel):
    name:str
    email:EmailStr
    password:str

class User_Login(BaseModel):
    email:EmailStr
    password:str